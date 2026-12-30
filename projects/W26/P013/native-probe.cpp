/* Exercise a bounded version of the upstream AirLib SimpleFlight fixture. */
#include <chrono>
#include <cmath>
#include <iostream>
#include <memory>
#include <mutex>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>

#include "common/SteppableClock.hpp"
#include "physics/FastPhysicsEngine.hpp"
#include "physics/PhysicsWorld.hpp"
#include "vehicles/multirotor/MultiRotorParamsFactory.hpp"
#include "vehicles/multirotor/MultiRotorPhysicsBody.hpp"
#include "QuaternionTest.hpp"
#include "SettingsTest.hpp"

namespace {

using namespace msr::airlib;

// Use the official fixture's 3 ms stepped timing and check pause explicitly.
void ProbeSimpleFlight(bool check_pause) {
    auto clock = std::make_shared<SteppableClock>(3e-3f);
    ClockFactory::get(clock);
    auto& settings = AirSimSettings::singleton();
    settings.load([] { return "Multirotor"; });
    auto params = MultiRotorParamsFactory::createConfig(
        settings.getVehicleSetting("SimpleFlight"), std::make_shared<SensorFactory>());
    auto api = params->createMultirotorApi();
    Kinematics kinematics(Kinematics::State::zero());
    kinematics.reset();
    Environment::State initial_environment{};
    initial_environment.geo_point = GeoPoint();
    Environment environment(initial_environment);
    MultiRotorPhysicsBody body(params.get(), api.get(), &kinematics, &environment);

    api->setSimulatedGroundTruth(&body.getKinematics(), &body.getEnvironment());
    api->reset();

    std::vector<UpdatableObject*> bodies = {&body};
    PhysicsWorld world(std::make_unique<FastPhysicsEngine>(), bodies, 3000000);
    std::string ready_message;
    if (!api || !api->isReady(ready_message)) {
        throw std::runtime_error("SimpleFlight initialization failed: " + ready_message);
    }

    const auto start = clock->nowNanos();
    const auto deadline = std::chrono::steady_clock::now() + std::chrono::seconds(2);
    while (clock->nowNanos() - start < 100000000 && std::chrono::steady_clock::now() < deadline) {
        std::this_thread::sleep_for(std::chrono::milliseconds(10));
    }
    const auto elapsed = clock->nowNanos() - start;
    if (elapsed < 100000000 || world.isPaused()) {
        throw std::runtime_error("Simulation time did not advance");
    }

    // Let any already scheduled tick finish before measuring a paused interval.
    if (check_pause) {
        world.pause(true);
        std::this_thread::sleep_for(std::chrono::milliseconds(12));
        const auto paused_time = clock->nowNanos();
        std::this_thread::sleep_for(std::chrono::milliseconds(45));
        if (!world.isPaused() || clock->nowNanos() != paused_time) {
            throw std::runtime_error("Paused simulation continued stepping");
        }
    }

    world.stopAsyncUpdator();
    const auto pose = kinematics.getState().pose.position;
    if (!pose.allFinite()) {
        throw std::runtime_error("Non-finite physics state");
    }
    std::cout << "elapsed_ns=" << elapsed << " time_step_ns=3000000 position_m="
              << pose.transpose() << " pause_checked=" << check_pause << '\n';
}

}  // namespace

int main(int argc, char** argv) {
    const std::string mode = argc > 1 ? argv[1] : "simulator";
    if (mode == "upstream") {
        QuaternionTest().run();
        SettingsTest().run();
        std::cout << "upstream_native_tests_passed=2\n";
        return 0;
    }
    ProbeSimpleFlight(mode == "pause");
    return 0;
}
