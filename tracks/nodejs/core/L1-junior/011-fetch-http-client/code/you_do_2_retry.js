import { getJson } from "./client.js";
import { startFakeApi } from "./fake-api.js";

async function withRetry(action, attempts) {
  for (let attempt = 1; ; attempt++) {
    try {
      return { attempt, value: await action() };
    } catch (error) {
      if (attempt === attempts) throw error;
    }
  }
}

const api = await startFakeApi();
const { attempt, value } = await withRetry(() => getJson(`${api.url}/flaky`), 5);
console.log(attempt, value);
api.close();
