import { once } from "node:events";
import { createReadStream } from "node:fs";
import { stat } from "node:fs/promises";
import { createServer } from "node:http";

const file = "public/style.css";

function makeEtag(info) {
  return `"${info.size}-${info.mtimeMs}"`;
}

const server = createServer(async (request, response) => {
  const etag = makeEtag(await stat(file));
  if (request.headers["if-none-match"] === etag) {
    response.writeHead(304).end();
    return;
  }
  response.writeHead(200, { ETag: etag });
  createReadStream(file).pipe(response);
}).listen(0);

await once(server, "listening");
const url = `http://localhost:${server.address().port}`;
const first = await fetch(url);
console.log(first.status, (await first.text()).length);
const second = await fetch(url, { headers: { "If-None-Match": first.headers.get("etag") } });
console.log(second.status, (await second.text()).length);
server.close();
