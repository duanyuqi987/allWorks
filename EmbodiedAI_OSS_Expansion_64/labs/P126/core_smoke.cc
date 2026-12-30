// 用固定 libchamp 与上游几何配置复验步态和运动学。
#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <stdexcept>

#include <body_controller/body_controller.h>
#include <kinematics/kinematics.h>
#include <leg_controller/leg_controller.h>
#include <gait_config.h>
#include <quadruped_description.h>

namespace {
constexpr champ::PhaseGenerator::Time kStartUs = 1'000'000;
constexpr champ::PhaseGenerator::Time kStepUs = 5'000;

struct Fixture {
    champ::QuadrupedBase base;
    champ::BodyController body{base};
    champ::LegController legs{base, kStartUs};
    champ::Kinematics joints{base};
    champ::Pose pose;

    Fixture() {
        champ::GaitConfig gait(KNEE_ORIENTATION, PANTOGRAPH_LEG, ODOM_SCALER, MAX_LINEAR_VELOCITY_X,
            MAX_LINEAR_VELOCITY_Y, MAX_ANGULAR_VELOCITY_Z, COM_X_TRANSLATION, SWING_HEIGHT,
            STANCE_DEPTH, STANCE_DURATION, NOMINAL_HEIGHT);
        base.setGaitConfig(gait);
        champ::URDF::loadFromHeader(base);
        pose.position.z = gait.nominal_height;
    }
};

// 检查条件失败时保留独立的失败原因。
void require(bool valid, const char* reason) {
    if (!valid) {
        throw std::runtime_error(reason);
    }
}

// 在原版站姿上验证零速度、12 个关节以及正逆运动学闭环。
float verify_standing(Fixture& trial) {
    geometry::Transformation target[4], recovered[4];
    champ::Velocities zero;
    float joints[12]{};
    trial.body.poseCommand(target, trial.pose);
    trial.legs.velocityCommand(target, zero, kStartUs);
    trial.joints.inverse(joints, target);
    require(std::all_of(joints, joints + 12, [](float value) { return std::isfinite(value); }), "站姿 IK 出现非有限量");
    trial.base.updateJointPositions(joints);
    trial.base.getFootPositions(recovered);
    float error = 0;
    for (int leg = 0; leg < 4; ++leg) {
        require(trial.base.legs[leg]->gait_phase(), "静止足端应为支撑相");
        error = std::max(error, std::hypot(target[leg].X() + trial.base.legs[leg]->hip.x() - recovered[leg].X(),
            target[leg].Y() + trial.base.legs[leg]->hip.y() - recovered[leg].Y(),
            target[leg].Z() + trial.base.legs[leg]->hip.z() - recovered[leg].Z()));
    }
    require(error < 1e-4F, "站姿正逆运动学不匹配");
    return error;
}

// 用固定微秒时钟观察两个对角支撑组合和足端抬升。
float verify_trot(Fixture& trial) {
    champ::Velocities speed;
    speed.linear.x = 0.16F;
    bool first_pair = false, second_pair = false;
    float peak_lift = 0;
    for (unsigned step = 0; step < 320; ++step) {
        geometry::Transformation foot[4];
        trial.body.poseCommand(foot, trial.pose);
        const float neutral_z = foot[0].Z();
        trial.legs.velocityCommand(foot, speed, kStartUs + step * kStepUs);
        auto& base = trial.base;
        first_pair |= base.lf.gait_phase() && base.rh.gait_phase() && !base.rf.gait_phase() && !base.lh.gait_phase();
        second_pair |= base.rf.gait_phase() && base.lh.gait_phase() && !base.lf.gait_phase() && !base.rh.gait_phase();
        peak_lift = std::max(peak_lift, foot[0].Z() - neutral_z);
    }
    require(first_pair && second_pair && peak_lift > 0.01F, "未观测到完整对角步态");
    return peak_lift;
}

// 用三轴超限速度检查上游速度裁剪。
void verify_velocity_limits(Fixture& trial) {
    champ::Velocities speed;
    speed.linear.x = 9;
    speed.linear.y = -9;
    speed.angular.z = 9;
    geometry::Transformation foot[4];
    trial.body.poseCommand(foot, trial.pose);
    trial.legs.velocityCommand(foot, speed, kStartUs + 2'000'000);
    require(speed.linear.x == MAX_LINEAR_VELOCITY_X && speed.linear.y == -MAX_LINEAR_VELOCITY_Y &&
        speed.angular.z == MAX_ANGULAR_VELOCITY_Z, "速度裁剪与配置不符");
}

// 对单腿超远足端目标，检查无法求得的俯仰关节输出保留调用方原值。
void verify_unreachable_target(Fixture& trial) {
    geometry::Transformation foot[4];
    trial.body.poseCommand(foot, trial.pose);
    foot[0].X() = 10;
    float hip = 0, upper = 13, lower = -13;
    champ::Kinematics::inverse(hip, upper, lower, trial.base.lf, foot[0]);
    require(upper == 13 && lower == -13, "不可达足端目标覆写了俯仰关节");
}
}  // namespace

int main() {
    try {
        Fixture trial;
        const float position_error = verify_standing(trial);
        const float peak_lift = verify_trot(trial);
        verify_velocity_limits(trial);
        verify_unreachable_target(trial);
        std::cout << "{\"checks_passed\":4,\"nominal_fk_ik_error_m\":" << position_error
                  << ",\"left_front_peak_lift_m\":" << peak_lift << ",\"opposing_diagonal_pairs\":2}\n";
    } catch (const std::exception& error) {
        std::cerr << error.what() << std::endl;
        return 1;
    }
}
