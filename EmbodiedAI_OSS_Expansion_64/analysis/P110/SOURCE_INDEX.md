# P110 Lifelong-Robot-Learning/LIBERO 上游源码入口

固定提交 `8f1084e3132a39270c3a13ebe37270a43ece2a01`，本次读取了 129 个实际检出文件。
Python 解析通过 89 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [requirements.txt](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/requirements.txt)
- [setup.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/setup.py)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

当前检出范围内未发现。

## 主要 Python 文件与入口符号

- [benchmark_scripts/check_task_suites.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/benchmark_scripts/check_task_suites.py) · `main`
- [benchmark_scripts/download_libero_datasets.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/benchmark_scripts/download_libero_datasets.py) · `parse_args`、`main`
- [benchmark_scripts/render_single_task.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/benchmark_scripts/render_single_task.py) · `render_task`、`main`
- [benchmark_scripts/shasum_files.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/benchmark_scripts/shasum_files.py) · `shasum_file`、`shasum_datasets`
- [scripts/collect_demonstration.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/scripts/collect_demonstration.py) · `collect_human_trajectory`、`gather_demonstrations_as_hdf5`
- [scripts/config_copy.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/scripts/config_copy.py) · `main`
- [scripts/create_dataset.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/scripts/create_dataset.py) · `main`
- [scripts/create_libero_task_example.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/scripts/create_libero_task_example.py) · `KitchenScene1`、`main`
- [scripts/create_template.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/scripts/create_template.py) · `create_problem_class_from_file`、`create_scene_xml_file`、`main`
- [scripts/libero_100_collect_demonstrations.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/scripts/libero_100_collect_demonstrations.py) · `collect_human_trajectory`、`gather_demonstrations_as_hdf5`
- [templates/problem_class_template.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/templates/problem_class_template.py) · `YOUR_CLASS_NAME`
- [libero/libero/__init__.py](https://github.com/Lifelong-Robot-Learning/LIBERO/blob/8f1084e3132a39270c3a13ebe37270a43ece2a01/libero/libero/__init__.py) · `get_default_path_dict`、`get_libero_path`、`set_libero_default_path`
