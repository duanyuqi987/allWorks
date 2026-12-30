# P041 MASt3R 的 Chateau 双图 CPU 复现

## 环境与输入

Ubuntu 22.04.5 上隔离部署系统 Python 3.10.12、PyTorch 2.7.1+cpu。分支采用官方 Chateau1.png 与 Chateau2.png 的双图匹配普通推理路径。DUSt3R 和 CroCo 的 Git 对象按主仓和子模块的固定提交检出到项目私有缓存。 [依赖](../../../runs/W10/P041/20261230T013424Z-env.uUm3k8/pip-freeze.txt) · [子模块记录](../../../runs/W10/P041/20261230T013424Z-env.uUm3k8/submodules.txt) · [官网案例](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/README.md#L238)

权重与配置由 Naver 的公开模型仓同一修订 06e7259f34c3060f322df5cb0c7b9094f57e41fc 提供。safetensors 文件为 2,754,661,648 字节，发行 SHA-256 为 0a615eb05fa9db654050aa655945ee5696e7c6c1b7f93f1ee8c37249010f6feb。源码、权重与训练材料有各自的非商业条款，本实验仅在本机用于课程学习。 [模型卡](https://huggingface.co/naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric/tree/06e7259f34c3060f322df5cb0c7b9094f57e41fc) · [权重许可说明](https://github.com/naver/mast3r/blob/f5209afc300cec36239a7ac992263f36847bbba0/CHECKPOINTS_NOTICE)

~~~bash
cd /media/ps/lanyuebot/ThirdWorks/allWorks
bash tools/run-check.sh W10 P041 env 600 -- bash "$PWD/projects/W10/P041/deploy.sh"
bash tools/run-check.sh W10 P041 env 180 -- bash "$PWD/tools/public-model-asset.sh" \
    https://huggingface.co/naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric/resolve/06e7259f34c3060f322df5cb0c7b9094f57e41fc/config.json P041/config.json
bash tools/run-check.sh W10 P041 env 1800 -- \
    /home/ps/anaconda3/envs/lanyue-vla-dev/bin/python "$PWD/projects/W10/P040/fetch_model.py" \
    https://huggingface.co/naver/MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric/resolve/06e7259f34c3060f322df5cb0c7b9094f57e41fc/model.safetensors \
    "$PWD/assets/P041/model.safetensors" 2754661648 \
    0a615eb05fa9db654050aa655945ee5696e7c6c1b7f93f1ee8c37249010f6feb
bash projects/W10/P041/verify.sh official
bash projects/W10/P041/verify.sh contract
~~~

## 匹配验证

独立互近邻对照检查 16 个已知对应，未知距离选项按预期返回错误。官方案例输出裁剪后像素坐标，以同一 RANSAC 参数对比 MASt3R 与 ORB 的内点率及近似对极像素误差。 [互近邻边界日志](../../../runs/W10/P041/20261230T014815Z-contract.eBkx7H/stdout.log)

| 实际结果 | 配对数 | RANSAC 内点数 | 内点率 | 内点 Sampson 距离中位数 | 本机计算时间 |
| --- | ---: | ---: | ---: | ---: | ---: |
| MASt3R 官方 Chateau 双图 | 1009 | 966 | 95.74% | 0.206 px | 推理与匹配 16.89 s |
| 同输入的 ORB 对照 | 371 | 21 | 5.66% | 0.226 px | 特征与匹配 0.346 s |

预处理后每张图输出 384×512×24 描述子。独立进程复跑得到逐字节相同的对应点档案，并在同一运行中通过 16 个固定配对及未知距离对照。两轮模型装载耗时 3.45、2.98 s，推理和匹配耗时 16.89、7.33 s。本组比较使用同场景的一对样例与同一 RANSAC 阈值。 [官方结果](../../../runs/W10/P041/20261230T021057Z-official.F0gV55/metrics.json) · [像素匹配档案](../../../runs/W10/P041/20261230T021057Z-official.F0gV55/matches.npz) · [课程复跑](../../../runs/W10/P041/20261230T021130Z-contract.HZ6MqD/metrics.json) · [模型校验结果](../../../runs/W10/P041/20261230T020955Z-env.I9lbnU/assets.sha256)
