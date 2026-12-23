import { once } from "node:events";

// Starts the app on a free port, sends each request, prints what came back and closes the server.
export async function demo(app, requests) {
  const server = app.listen(0);
  await once(server, "listening");
  const base = `http://localhost:${server.address().port}`;
  for (const [method, path, options = {}] of requests) {
    const response = await fetch(base + path, { method, signal: AbortSignal.timeout(500), ...options });
    const body = (await response.text()).trim();
    const html = response.status >= 400 && body.startsWith("<!DOCTYPE");
    console.log(`${method} ${path} -> ${response.status}${html || !body ? "" : " " + body}`);
  }
  server.closeAllConnections();
  server.close();
}

export const json = (data) => ({ headers: { "content-type": "application/json" }, body: JSON.stringify(data) });
