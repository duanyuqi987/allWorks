# P026 PHC 部署与官方评估

独立 CPU 对照环境使用 Python 3.10、PyTorch 2.3.1+cpu、NumPy 1.26.4。源码许可是 BSD 3-Clause Clear。README 的 PHC+ 关键点模型在单环境下加载基准站姿及公开 checkpoint 测试。实跑在 `phc/utils/config.py` 导入 Isaac Gym Runtime 时退出 1。后续匹配的 SMPL 参数需从数据方取得并接受独立条款，资产准备表见官方 README。新入口另需可用的 Isaac Lab/Isaac Sim 和相同资产。[官方案例](https://github.com/ZhengyiLuo/PHC/blob/846988d433ce1f341e85ac6fbd2cd51911bb3341/README.MD#L207) · [参数数据](https://github.com/ZhengyiLuo/PHC/blob/846988d433ce1f341e85ac6fbd2cd51911bb3341/README.MD#L133) · [新版评估入口](https://github.com/ZhengyiLuo/PHC/blob/846988d433ce1f341e85ac6fbd2cd51911bb3341/scripts/README_eval_config.md) · [NVIDIA 历史运行时](https://developer.nvidia.com/isaac-gym/download)

```bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
repo="$PWD/upstream/W17/P026"
python="$PWD/envs/P026/cpu-contract/bin/python"
bash tools/run-check.sh W17 P026 official 60 -- env PYTHONPATH="$repo" "$python" "$repo/phc/run_hydra.py" learning=im_mcp_big exp_name=phc_comp_kp_2 env.obs_v=7 env=env_im_getup_mcp robot=smpl_humanoid robot.real_weight_porpotion_boxes=False env.motion_file=sample_data/amass_isaac_standing_upright_slim.pkl "env.models=['output/HumanoidIm/phc_kp_2/Humanoid.pth']" env.num_prim=3 env.num_envs=1 headless=True epoch=-1 test=True
bash tools/run-check.sh W17 P026 upstream-test 70 -- env PYTHONPATH="$repo" "$python" -c 'import numpy as np, runpy, torch; np.random.seed(42); torch.manual_seed(42); runpy.run_module("poselib.poselib.core.tests.test_rotation",run_name="__main__"); print("upstream_rotation_assertions=passed")'
bash tools/run-check.sh W17 P026 contract 60 -- "$python" "$PWD/projects/W17/P026/verify_reset.py"
```

上游 PoseLib 保持旋转后返回原向量的断言通过。2 项课程断言通过，过阈值、时间截止与保护期得到对应的不同标记，目标进展奖励上限为 3。当前有可运行的部件测试，完整策略、动作数据预处理和起身闭环受运行时与资产约束。

[环境冻结](../../../runs/W17/P026/20261230T015048Z-env.QYlP13/pip-freeze.txt) · [官方失败日志](../../../runs/W17/P026/20261230T015052Z-official.BDYU7p/stderr.log) · [PoseLib 测试](../../../runs/W17/P026/20261230T015052Z-upstream-test.yXXmsw/stdout.log) · [课程测试](../../../runs/W17/P026/20261230T015053Z-contract.0hLNSo/stderr.log)
