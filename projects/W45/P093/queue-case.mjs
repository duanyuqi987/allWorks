import assert from "node:assert/strict";
import { setTimeout } from "node:timers/promises";
import { Worker } from "@trigger.dev/redis-worker";
import { z } from "zod/v4";

const attempts = new Map();
const results = new Map();
const worker = new Worker({
  name: "allworks-course-worker",
  redisOptions: {
    host: "redis",
    port: 6379,
    password: process.env.P093_REDIS_PASS,
  },
  catalog: {
    square: {
      schema: z.object({ value: z.number() }),
      visibilityTimeoutMs: 1000,
      retry: { maxAttempts: 3, minTimeoutInMs: 10, maxTimeoutInMs: 10, randomize: false },
    },
  },
  jobs: {
    square: async ({ id, payload }) => {
      const count = (attempts.get(id) ?? 0) + 1;
      attempts.set(id, count);
      if (payload.value === 3 && count === 1) {
        throw new Error("generated first-attempt failure");
      }
      results.set(id, payload.value ** 2);
    },
  },
  concurrency: { workers: 1, tasksPerWorker: 2 },
}).start();

try {
  for (let value = 1; value <= 4; value += 1) {
    await worker.enqueue({ id: `course-${value}`, job: "square", payload: { value } });
  }
  const deadline = Date.now() + 15000;
  let outstanding = await worker.queue.size({ includeFuture: true });
  while ((results.size !== 4 || outstanding !== 0) && Date.now() < deadline) {
    await setTimeout(100);
    outstanding = await worker.queue.size({ includeFuture: true });
  }
  assert.deepEqual(Object.fromEntries([...results].sort()), {
    "course-1": 1, "course-2": 4, "course-3": 9, "course-4": 16,
  });
  assert.equal(attempts.get("course-3"), 2);
  assert.equal(outstanding, 0);
  console.log(JSON.stringify({ completed: results.size, attempts: Object.fromEntries(attempts), outstanding }));
} finally {
  await worker.stop();
}
