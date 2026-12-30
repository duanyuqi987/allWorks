// 用 Unitree 上游桥接类核对 MuJoCo 与隔离 DDS 的电机状态和力矩。
#include <algorithm>
#include <chrono>
#include <cmath>
#include <fstream>
#include <ifaddrs.h>
#include <memory>
#include <mutex>
#include <net/if.h>
#include <optional>
#include <stdexcept>
#include <string>
#include <thread>

#include <nlohmann/json.hpp>
#include "unitree_sdk2_bridge.h"

namespace {
using json = nlohmann::json;
constexpr float kRequestedTorque = 0.125F;
constexpr int kDomainId = 183;
constexpr int kUpstreamDomainId = 1;
constexpr int kWarmupSteps = 40;

// 即使直接运行二进制，也要求所有接口都是 lo，避免连接实体网络。
void require_loopback_only() {
    ifaddrs* interfaces = nullptr;
    if (getifaddrs(&interfaces) != 0) {
        throw std::runtime_error("无法检查网络接口");
    }
    std::unique_ptr<ifaddrs, decltype(&freeifaddrs)> list(interfaces, freeifaddrs);
    if (list == nullptr) {
        throw std::runtime_error("未发现回环接口");
    }
    for (const ifaddrs* item = list.get(); item != nullptr; item = item->ifa_next) {
        if (std::string(item->ifa_name) != "lo" || (item->ifa_flags & IFF_LOOPBACK) == 0) {
            throw std::runtime_error("仿真 DDS 仅允许独立回环接口");
        }
    }
}

// 保存真实 SDK 订阅回调中的最后一条状态，供同步验证使用。
template <typename State>
class Inbox {
public:
    void receive(const void* raw) {
        std::lock_guard<std::mutex> lock(mutex_);
        last_ = *static_cast<const State*>(raw);
    }

    std::optional<State> read() {
        std::lock_guard<std::mutex> lock(mutex_);
        return last_;
    }

private:
    std::mutex mutex_;
    std::optional<State> last_;
};

// 核对 DDS 的 q、dq、tau_est 与当前 MuJoCo 传感器三组读数。
template <typename State>
double joint_state_error(const mjModel& model, const mjData& data, const State& state) {
    double max_error = 0;
    for (int index = 0; index < model.nu; ++index) {
        const auto& motor = state.motor_state().at(index);
        const double errors[] = {std::abs(motor.q() - data.sensordata[index]),
            std::abs(motor.dq() - data.sensordata[index + model.nu]),
            std::abs(motor.tau_est() - data.sensordata[index + 2 * model.nu])};
        for (const double error : errors) {
            if (!std::isfinite(error)) {
                throw std::runtime_error("DDS 状态出现非有限量");
            }
            max_error = std::max(max_error, error);
        }
    }
    return max_error;
}

// 在场景冻结时交替运行上游桥接与 DDS 回调，等待虚拟命令和物理状态。
template <typename Bridge, typename State, typename Command>
State exchange(Bridge& bridge, mjData& data) {
    Inbox<State> inbox;
    unitree::robot::ChannelSubscriber<State> subscriber("rt/lowstate");
    subscriber.InitChannel([&inbox](const void* raw) { inbox.receive(raw); }, 1);
    Command publisher;
    for (int attempt = 0; attempt < 200; ++attempt) {
        if (publisher.trylock()) {
            publisher.msg_.motor_cmd().at(0).tau() = kRequestedTorque;
            publisher.unlockAndPublish();
        }
        bridge.run();
        if (auto state = inbox.read(); state && std::abs(data.ctrl[0] - kRequestedTorque) < 1e-6) {
            return *state;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    throw std::runtime_error("隔离 DDS 未收到状态或虚拟低层命令");
}

// 运行上游桥接类，核对两方向传输，再对同一仿真模型执行一个物理步。
template <typename Bridge, typename State, typename Command>
json verify_bridge(mjModel& model, mjData& data, const char* idl) {
    Bridge bridge(&model, &data);
    const State state = exchange<Bridge, State, Command>(bridge, data);
    const double max_error = joint_state_error(model, data, state);
    if (!std::isfinite(max_error) || max_error > 1e-5) {
        throw std::runtime_error("DDS 电机状态与 MuJoCo 传感器不一致");
    }
    const double torque = data.ctrl[0];
    const int first_joint = model.actuator_trnid[0];
    mj_step(&model, &data);
    return {{"idl", idl}, {"domain", kDomainId}, {"motor_count", model.nu},
            {"motor0_joint", mj_id2name(&model, mjOBJ_JOINT, first_joint)},
            {"measured_dds_tick_ms", state.tick()}, {"max_dds_joint_state_error", max_error},
            {"simulator_motor0_command_nm", torque}, {"post_step_actuator_force", data.actuator_force[0]},
            {"warmup_steps", kWarmupSteps}, {"final_sim_time_s", data.time}};
}

// 接收上游 Python 原始示例的虚拟命令，同时用官方桥接类发布状态。
json verify_upstream_peer(mjModel& model, mjData& data) {
    Go2Bridge bridge(&model, &data);
    int confirmed_motors = 0;
    for (int attempt = 0; attempt < 400; ++attempt) {
        bridge.run();
        if (std::all_of(data.ctrl, data.ctrl + model.nu, [](double value) { return value == 1.0; })) {
            confirmed_motors = model.nu;
            break;
        }
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    if (confirmed_motors != 12) {
        throw std::runtime_error("上游示例的 12 路虚拟力矩未全部收到");
    }
    for (int cycle = 0; cycle < 150; ++cycle) {
        bridge.run();
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    return {{"domain", kUpstreamDomainId}, {"motor_count", confirmed_motors},
            {"simulator_command_nm", data.ctrl[0]}, {"simulated_time_s", data.time}};
}

// 固定 Go2 与 G1 的官方场景和 SDK 消息类型，禁止任意设备参数。
json verify_model(const std::string& robot, const std::string& scene) {
    char error[512]{};
    std::unique_ptr<mjModel, decltype(&mj_deleteModel)> model(mj_loadXML(scene.c_str(), nullptr, error, sizeof(error)), mj_deleteModel);
    if (model == nullptr) {
        throw std::runtime_error(error);
    }
    std::unique_ptr<mjData, decltype(&mj_deleteData)> data(mj_makeData(model.get()), mj_deleteData);
    for (int step = 0; step < kWarmupSteps; ++step) {
        mj_step(model.get(), data.get());
    }
    mj_forward(model.get(), data.get());
    param::config.robot = robot;
    param::config.robot_scene = scene;
    if (robot == "upstream-go2" && model->nu == 12) {
        return verify_upstream_peer(*model, *data);
    }
    if (robot == "go2" && param::ResolveIdlType(robot, model->nu, param::IDL_AUTO) == param::IDL_GO) {
        return verify_bridge<Go2Bridge, unitree_go::msg::dds_::LowState_, unitree::robot::go2::publisher::LowCmd>(*model, *data, "unitree_go");
    }
    if (robot == "g1" && param::ResolveIdlType(robot, model->nu, param::IDL_AUTO) == param::IDL_HG) {
        return verify_bridge<G1Bridge, unitree_hg::msg::dds_::LowState_, unitree::robot::g1::publisher::LowCmd>(*model, *data, "unitree_hg");
    }
    throw std::runtime_error("官方场景与 IDL 类型不符");
}
}  // namespace

int main(int argc, char** argv) {
    try {
        if (argc != 4) {
            throw std::runtime_error("用法：bridge-smoke {go2|g1|upstream-go2} 场景路径 输出");
        }
        require_loopback_only();
        const int domain = std::string(argv[1]) == "upstream-go2" ? kUpstreamDomainId : kDomainId;
        unitree::robot::ChannelFactory::Instance()->Init(domain, "lo");
        const json metrics = verify_model(argv[1], argv[2]);
        std::ofstream output(argv[3]);
        output << metrics.dump(2) << '\n';
        if (!output) {
            throw std::runtime_error("无法写入 DDS 验收指标");
        }
        std::cout << metrics.dump(2) << std::endl;
    } catch (const std::exception& error) {
        std::cerr << error.what() << std::endl;
        return 1;
    }
}
