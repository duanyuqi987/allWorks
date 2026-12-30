import assert from "node:assert/strict";
import { retry } from "@trigger.dev/sdk";

const options = { maxAttempts: 3, minTimeoutInMs: 15, maxTimeoutInMs: 15, randomize: false };
const attempts = [];
const value = await retry.onThrow(async ({ attempt }) => {
  attempts.push(attempt);
  return { foo: "bar" };
}, options);
assert.deepEqual(attempts, [1]);
assert.deepEqual(value, { foo: "bar" });

const failed = [];
await assert.rejects(
  retry.onThrow(async ({ attempt }) => {
    failed.push(attempt);
    throw new Error("synthetic temporary fault");
  }, options),
  /inside a task\.run\(\)/,
);
assert.deepEqual(failed, [1]);
console.log(JSON.stringify({ initial_attempts: attempts, result: value, out_of_task_wait_refused: true }));
