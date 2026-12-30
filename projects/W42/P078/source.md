# W42 P078 Stagehand 源码导读

固定提交 `5ef2e6f9e0c6c75802906b54dc4941282f53a3ef`，TypeScript SDK `4.5.0`，MIT 许可。 [上游源码](https://github.com/browserbase/stagehand/tree/5ef2e6f9e0c6c75802906b54dc4941282f53a3ef) · [LICENSE](../../../upstream/W42/P078/LICENSE)

## 从 TypeScript 到浏览器

1. README 的本地例先调用 `localBrowser.launch()`，再创建 `Stagehand`。`launchChrome()` 解析 Chrome 路径，建立用户目录，开启 DevTools 端口并等待 Chromium。直接走 `BrowserContext.pages()` 可以取得 `Page`，用于导航、定位和确定性点击。 [README.md 第 54 行](../../../upstream/W42/P078/README.md#L54) · [browser/factories.ts 第 76 行](../../../upstream/W42/P078/packages/sdk-ts/src/browser/factories.ts#L76) · [browser/localBrowser.ts 第 110 行](../../../upstream/W42/P078/packages/sdk-ts/src/browser/localBrowser.ts#L110)
2. `connectBrowser()` 建立 CDP 连接，加载项目构建的扩展，并经 Service Worker 建立 RPC 控制通道。`Stagehand.create()` 初始化此浏览器上的会话，处理初始化失败和资源释放。 [browser/factories.ts 第 254 行](../../../upstream/W42/P078/packages/sdk-ts/src/browser/factories.ts#L254) · [stagehand.ts 第 96 行](../../../upstream/W42/P078/packages/sdk-ts/src/stagehand.ts#L96) · [extensionAssets.ts 第 19 行](../../../upstream/W42/P078/packages/sdk-ts/src/extensionAssets.ts#L19)
3. `act()`、`observe()` 和 `extract()` 绑定目标页并发 RPC 请求。扩展控制器选择页与模型的适配器，`actService` 处理动作执行。`ClientLLMSchema` 允许在 TypeScript SDK 进程内提供推理回调。 [stagehand.ts 第 259 行](../../../upstream/W42/P078/packages/sdk-ts/src/stagehand.ts#L259) · [stagehandController.ts 第 101 行](../../../upstream/W42/P078/packages/extension/controllers/stagehandController.ts#L101) · [actService.ts 第 149 行](../../../upstream/W42/P078/packages/extension/services/actService.ts#L149) · [clientSchemas.ts 第 271 行](../../../upstream/W42/P078/packages/sdk-ts/src/clientSchemas.ts#L271)

## 上游验收入口

`stagehandLaunchConnectSmoke.test.ts` 启动真实 Chrome 和回环网页，使用进程内固定模型回调，覆盖导航、表单、跨页截图、`extract()`、`observe()`、`act()`、指标及重连。`localBrowser.test.ts` 和 `runtimeCompatibility.test.ts` 分别验证启动任务和运行时协商边界。 [真实浏览器测试第 41 行](../../../upstream/W42/P078/packages/sdk-ts/tests/browser-runtime/stagehandLaunchConnectSmoke.test.ts#L41) · [本地启动单测](../../../upstream/W42/P078/packages/sdk-ts/tests/browser/localBrowser.test.ts) · [兼容性单测](../../../upstream/W42/P078/packages/sdk-ts/tests/runtimeCompatibility.test.ts)
