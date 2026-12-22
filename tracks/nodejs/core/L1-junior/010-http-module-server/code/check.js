import { once } from "node:events";
import { createApp } from "./app.js";

const server = createApp().listen(0);
await once(server, "listening");
const base = `http://localhost:${server.address().port}`;

async function call(method, path, body) {
  const response = await fetch(base + path, { method, body });
  console.log(method, path, response.status, await response.text());
}

await call("GET", "/tasks");
await call("POST", "/tasks", JSON.stringify({ title: " Học stream " }));
await call("POST", "/tasks", "{hỏng");
await call("POST", "/tasks", "null");
await call("POST", "/tasks", JSON.stringify({ title: "x".repeat(2000) }));
await call("DELETE", "/tasks");
await call("GET", "/users");
server.close();
