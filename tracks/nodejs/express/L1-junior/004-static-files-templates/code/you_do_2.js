import path from "node:path";
import express from "express";

const app = express();
app.use(express.static(path.join(import.meta.dirname, "public"), { maxAge: "1d", etag: true }));

const server = app.listen(0);
await new Promise((resolve) => server.once("listening", resolve));
const url = `http://localhost:${server.address().port}/css/site.css`;
const first = await fetch(url);
console.log(first.status, first.headers.get("cache-control"));
const again = await fetch(url, { headers: { "if-none-match": first.headers.get("etag"), "cache-control": "max-age=0" } });
console.log(again.status);
server.closeAllConnections();
server.close();
