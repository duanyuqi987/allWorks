#include <cmath>
#include <iomanip>
#include <iostream>
#include <memory>

#include <mujoco/mujoco.h>

// 用原生 C API 推进 100 步并检验自由落体的解析误差。
int verify_fall(const mjModel* model, mjData* data) {
  for (int step = 0; step < 100; ++step) {
    mj_step(model, data);
  }
  const double time = data->time;
  const double height = data->qpos[2];
  const double reference = 1.0 - 0.5 * 9.81 * time * time;
  const double error_m = std::abs(height - reference);
  std::cout << std::setprecision(16)
            << "{\"engine\":\"" << mj_versionString()
            << "\",\"steps\":100,\"time_s\":" << time
            << ",\"height_m\":" << height
            << ",\"analytic_error_m\":" << error_m << "}\n";
  return std::isfinite(error_m) && error_m < 0.003 && std::abs(time - 0.2) < 1e-12 ? 0 : 1;
}

// 从输入路径载入与 Python 实验对应的模型，并通过 RAII 释放原生对象。
int main(int argc, char** argv) {
  if (argc != 2) {
    std::cerr << "用法：mujoco_cpp <球模型 MJCF 路径>\n";
    return 2;
  }
  char error[1024]{};
  const std::unique_ptr<mjModel, decltype(&mj_deleteModel)> model(
      mj_loadXML(argv[1], nullptr, error, sizeof(error)), mj_deleteModel);
  if (!model || model->nq != 7 || model->nv != 6) {
    std::cerr << "未能载入一个自由球模型：" << error << '\n';
    return 1;
  }
  const std::unique_ptr<mjData, decltype(&mj_deleteData)> data(
      mj_makeData(model.get()), mj_deleteData);
  if (!data) {
    std::cerr << "无法分配仿真状态\n";
    return 1;
  }
  return verify_fall(model.get(), data.get());
}
