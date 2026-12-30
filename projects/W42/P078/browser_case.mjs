import assert from "node:assert/strict";
import { readFile, writeFile } from "node:fs/promises";
import { createServer } from "node:http";
import { pathToFileURL } from "node:url";

const root = process.env.EW_ROOT;
const run = process.env.EW_RUN_DIR;
const entry = `${root}/envs/P078/source/packages/sdk-ts/dist/index.mjs`;
const { localBrowser, Stagehand } = await import(pathToFileURL(entry));
const html = await readFile(`${root}/assets/P078/fixture.html`);
const site = createServer((_req, res) => {
  res.writeHead(200, { "content-type": "text/html; charset=utf-8" });
  res.end(html);
});

// 使用真实浏览器操作同一个页面，分别断言空输入和正常提交的 DOM 结果。
async function verifyBrowser(browser, origin) {
  const stagehand = await Stagehand.create({ browser, logging: { level: "off" } });
  try {
    const [page] = await browser.context.pages();
    await page.goto(origin);
    const locator = page.locator("#result");
    const button = page.getByRole("button", { name: "登记" });
    assert.equal(await locator.textContent(), "waiting");
    await button.click();
    const empty = await locator.textContent();
    await page.locator("#workstation").fill("A-42");
    await button.click();
    const filled = await locator.textContent();
    assert.deepEqual({ empty, filled }, { empty: "missing-workstation", filled: "saved:A-42" });
    return { empty, filled, title: await page.title(), packages: "Stagehand TS 4.5.0 source build" };
  } finally {
    await stagehand.close();
  }
}

try {
  await new Promise((resolve, reject) => site.once("error", reject).listen(0, "127.0.0.1", resolve));
  const origin = `http://127.0.0.1:${site.address().port}/`;
  const browser = await localBrowser.launch({ headless: true, executablePath: process.env.CHROME_PATH });
  try {
    const result = await verifyBrowser(browser, origin);
    await writeFile(`${run}/result.json`, JSON.stringify(result, null, 2) + "\n");
    console.log(JSON.stringify(result));
  } finally {
    await browser.close();
  }
} finally {
  await new Promise(resolve => site.close(resolve));
}
