"use strict";

const assert = require("node:assert/strict");
const { randomUUID } = require("node:crypto");
const { writeFile } = require("node:fs/promises");
const { createRequire } = require("node:module");
const path = require("node:path");

const fromKuma = createRequire(path.join(process.env.EW_KUMA_SOURCE, "package.json"));
const { io } = fromKuma("socket.io-client");
const base = "http://127.0.0.1:15301";

/** 等待首启服务发出 setup 事件，再开始双向请求。 */
async function awaitSetup(socket) {
    await new Promise((resolve, reject) => {
        const timeout = setTimeout(() => reject(new Error("setup event not received")), 10000);
        socket.once("setup", () => {
            clearTimeout(timeout);
            resolve();
        });
        socket.once("connect_error", error => {
            clearTimeout(timeout);
            reject(error);
        });
        socket.connect();
    });
}

/** 初始化运行目录内的独立数据库，再登录本次创建的课程账号。 */
async function initialize(socket) {
    const call = socket.timeout(7000);
    const username = "course";
    const password = randomUUID() + "!Lab";
    assert.equal((await call.emitWithAck("setup", username, password)).ok, true);
    assert.equal((await call.emitWithAck("login", { username, password })).ok, true);
}

/** 创建本机 Push 监控项，验证有效和无效令牌的真实 HTTP 结果。 */
async function testPush(socket) {
    const token = randomUUID().replaceAll("-", "").slice(0, 16);
    const monitor = await socket.timeout(7000).emitWithAck("add", {
        name: "workcell", type: "push", active: true, interval: 60,
        retryInterval: 60, maxretries: 0, resendInterval: 0, upsideDown: false,
        pushToken: token, notificationIDList: {}, accepted_statuscodes: ["200-299"],
        conditions: [], rabbitmqNodes: [], kafkaProducerBrokers: [], kafkaProducerSaslOptions: {},
    });
    assert.equal(monitor.ok, true, monitor.msg);
    const valid = await fetch(`${base}/api/push/${token}?status=up&msg=ready`);
    const invalid = await fetch(`${base}/api/push/missing-course-token?status=up`);
    assert.equal((await valid.json()).ok, true);
    assert.equal((await invalid.json()).ok, false);
    return { monitor_id: monitor.monitorID, valid_status: valid.status, invalid_status: invalid.status };
}

/** 保存指标并断开这次实验的客户端。 */
async function main() {
    const socket = io(base, {
        transports: ["websocket"], reconnection: false, autoConnect: false, extraHeaders: { Origin: base },
    });
    try {
        await awaitSetup(socket);
        await initialize(socket);
        const metrics = await testPush(socket);
        const output = JSON.stringify(metrics);
        await writeFile(path.join(process.env.EW_RUN_DIR, "metrics.json"), output + "\n");
        console.log(output);
    } finally {
        socket.disconnect();
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
