# P149 jhacksman/OpenSCAD-MCP-Server 上游源码入口

固定提交 `494bccf8d6ed0d3e01526a0c294099993e22f805`，本次读取了 99 个实际检出文件。
Python 解析通过 63 个，失败 0 个。使用 Python 3.12.13。
本节是静态检查。执行官方案例、构建扩展和运行上游测试均以对应阶段的实测为准。

## 构建与环境清单

- [legacy/requirements.txt](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/requirements.txt)
- [pyproject.toml](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/pyproject.toml)
- [requirements.txt](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/requirements.txt)

## 上游样例候选

当前检出范围内未发现。

## 上游测试候选

- [legacy/old/test_sam2_segmentation.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/old/test_sam2_segmentation.py)
- [legacy/src/testing/__init__.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/src/testing/__init__.py)
- [legacy/src/testing/primitive_tester.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/src/testing/primitive_tester.py)
- [legacy/src/testing/test_primitives.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/src/testing/test_primitives.py)
- [legacy/test_complete_workflow.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_complete_workflow.py)
- [legacy/test_cuda_mvs.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_cuda_mvs.py)
- [legacy/test_gemini_api.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_gemini_api.py)
- [legacy/test_image_approval.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_image_approval.py)
- [legacy/test_image_approval_workflow.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_image_approval_workflow.py)
- [legacy/test_image_to_model_pipeline.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_image_to_model_pipeline.py)
- [legacy/test_model_selection.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_model_selection.py)
- [legacy/test_multi_view_pipeline.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_multi_view_pipeline.py)

## 主要 Python 文件与入口符号

- [legacy/test_complete_workflow.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_complete_workflow.py) · `TestCompleteWorkflow`
- [legacy/test_cuda_mvs.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_cuda_mvs.py) · `TestCUDAMVS`
- [legacy/test_gemini_api.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_gemini_api.py) · `TestGeminiAPI`
- [legacy/test_image_approval.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_image_approval.py) · `TestImageApproval`
- [legacy/test_image_approval_workflow.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_image_approval_workflow.py) · `TestImageApprovalWorkflow`
- [legacy/test_image_to_model_pipeline.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_image_to_model_pipeline.py) · `test_pipeline`
- [legacy/test_model_selection.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_model_selection.py) · `test_model_selection`
- [legacy/test_multi_view_pipeline.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_multi_view_pipeline.py) · `TestMultiViewPipeline`
- [legacy/test_rabbit_direct.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_rabbit_direct.py) · `generate_image`
- [legacy/test_remote_cuda_mvs.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/test_remote_cuda_mvs.py) · `TestRemoteCUDAMVS`
- [scripts/test_docker.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/scripts/test_docker.py) · `docker`、`data`、`session_for`、`check`
- [legacy/old/download_sam2_checkpoint.py](https://github.com/jhacksman/OpenSCAD-MCP-Server/blob/494bccf8d6ed0d3e01526a0c294099993e22f805/legacy/old/download_sam2_checkpoint.py) · `download_checkpoint`、`main`
