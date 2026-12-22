import { startFakeApi } from "./fake-api.js";

async function postJson(url, data) {
  const response = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
    signal: AbortSignal.timeout(2000),
  });
  if (!response.ok) throw new Error(`API trả về ${response.status}`);
  return response.json();
}

const api = await startFakeApi();
console.log(await postJson(`${api.url}/echo`, { title: "Học fetch" }));
api.close();
