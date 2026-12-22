import { getJson } from "./client.js";
import { startFakeApi } from "./fake-api.js";

const api = await startFakeApi();
const call = () => getJson(`${api.url}/wait`);

let start = performance.now();
for (let i = 0; i < 3; i++) await call();
const oneByOne = performance.now() - start;

start = performance.now();
await Promise.all([call(), call(), call()]);
const together = performance.now() - start;

console.log("nối tiếp chậm hơn:", oneByOne > together);
api.close();
