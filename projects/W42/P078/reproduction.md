# W42 P078 Stagehand 部署、复现和验证

本机为 Ubuntu 22.04.5 x86_64。使用 Node.js 24.15.0、pnpm 11.25.0 和 Vitest 4.1.12。`git archive` 将固定提交复制到 `envs/P078/source`，按 `pnpm-lock.yaml` 安装 SDK 及扩展的工作区依赖。生产构建先生成扩展，再构建 TypeScript SDK 4.5.0。 [依赖部署](../../../runs/W42/P078/20261230T023820Z-env.wrwmF3/stdout.log) · [构建日志](../../../runs/W42/P078/20261230T023901Z-build.KBW9QI/stdout.log)

## 复跑

```bash
cd /home/ps/ThirdWorks/allWorks
EW078_ROOT="$PWD"
EW078_SOURCE="$PWD/envs/P078/source"
EW078_CHROME="$PWD/cache/P078/chrome-161.0.8219.4"
mkdir -p "$EW078_SOURCE" "$EW078_CHROME"
git -C upstream/W42/P078 archive 5ef2e6f9e0c6c75802906b54dc4941282f53a3ef | tar -x -C "$EW078_SOURCE"
cd "$EW078_SOURCE"
CI=true PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm_config_manage_package_manager_versions=false \
  pnpm --filter @browserbasehq/stagehand-extension... --filter @browserbasehq/stagehand... --filter . \
  install --frozen-lockfile --ignore-scripts --network-concurrency=6 --store-dir "$EW078_ROOT/cache/P078/pnpm"
RAYON_NUM_THREADS=4 pnpm --filter @browserbasehq/stagehand-extension run build
RAYON_NUM_THREADS=4 pnpm -r --workspace-concurrency=3 --filter @browserbasehq/stagehand... run build
cd "$EW078_ROOT"
python3 projects/W42/P078/download-asset.py \
  https://storage.googleapis.com/chrome-for-testing-public/161.0.8219.4/linux64/chrome-linux64.zip \
  "$EW078_CHROME/chrome.zip" 218035902 md5 25981b4d9920d73cc99cc0c5f2146601 --workers 8
unzip -q -o "$EW078_CHROME/chrome.zip" -d "$EW078_CHROME"
tools/run-check.sh W42 P078 official 180 -- bash "$PWD/projects/W42/P078/run-local.sh" official
tools/run-check.sh W42 P078 upstream-test 150 -- bash "$PWD/projects/W42/P078/run-local.sh" upstream
tools/run-check.sh W42 P078 contract 125 -- bash "$PWD/projects/W42/P078/run-local.sh" contract
```

## 输入和实跑

| 项目 | 记录 |
| --- | --- |
| 浏览器资产 | Google Chrome for Testing 161.0.8219.4 的 Linux x64 完整发行包，按该归档的发布端摘要校验。归档 SHA-256 `bab3d35844e4db61a3393fef2347fb6c8f41d2e8a5eaafb2aa87e4696684d859`。许可随发行包及第三方组件提供。 [下载与校验记录](../../../runs/W42/P078/20261230T024631Z-env.cAITc9/stdout.log) · [Chrome for Testing 下载说明](https://github.com/GoogleChromeLabs/chrome-for-testing) |
| 官方本地 SDK 用例 | 17 项通过，4.50 秒。源码提交自带的快测在真实 Chromium 上覆盖导航、观察、表单点击、结构化抽取、截图、Cookie、剪贴板和会话重连。数据来自上游测试的回环网页，推理使用测试内的固定回调。 [Vitest JSON](../../../runs/W42/P078/20261230T025030Z-official.p1QcgA/vitest.json) |
| 上游自动化测试 | 本地浏览器启动配置 25 项，运行时兼容性 21 项，合计 46 项通过。 [Vitest JSON](../../../runs/W42/P078/20261230T024355Z-upstream-test.saZ9ZG/vitest.json) |
| 课程自动化正负对照 | 自写登记页面，空输入得到 `missing-workstation`，填入 `A-42` 得到 `saved:A-42`。回执来自 DOM。页面 SHA-256 `9f3b5bce8815346b8f9370ffb758ce8a73b4b638cf05a63bd557b771e80738a8`。 [页面](../../../assets/P078/fixture.html) · [结果 JSON](../../../runs/W42/P078/20261230T025030Z-contract.9Jm2r6/result.json) |

初次 SDK 构建因扩展 ZIP 缺失失败，先编译工作区扩展后通过。Chromium Headless Shell 不实现 `Extensions.loadUnpacked`，完整 Chrome 用于扩展通道。完整 Chrome 的首轮启动又因 `SingletonSocket` 路径过长退出，改用独立短路径后两项浏览器验收均退出 0。所有浏览器执行只在独立网络命名空间内访问回环网页。云模型推理和 Browserbase 会话未运行。 [构建失败证据](../../../runs/W42/P078/20261230T023631Z-build.Aiwee1/stderr.log) · [Headless Shell 证据](../../../runs/W42/P078/20261230T024523Z-official.FbfWei/stderr.log) · [Chromium 启动日志](../../../runs/W42/P078/20261230T025000Z-official.Cw73HQ/chrome.log)
