import assert from "node:assert/strict";
import { once } from "node:events";
import { after, before, test } from "node:test";
import { createApp } from "./app.js";

const lines = [];
let server;
let base;

before(async () => {
  server = createApp((line) => lines.push(line)).listen(0);
  await once(server, "listening");
  base = `http://localhost:${server.address().port}`;
});
after(() => {
  server.closeAllConnections();
  server.close();
});

test("home and team answer 200 with HTML", async () => {
  for (const path of ["/", "/team"]) {
    const response = await fetch(base + path);
    assert.equal(response.status, 200);
    assert.match(response.headers.get("content-type"), /text\/html/);
  }
});

test("unknown member is 404", async () => {
  assert.equal((await fetch(`${base}/team/nobody`)).status, 404);
});

test("static file is served and logged", async () => {
  const response = await fetch(`${base}/style.css`);
  assert.equal(response.status, 200);
  await response.text();
  assert.ok(lines.includes("GET /style.css 200"));
});
