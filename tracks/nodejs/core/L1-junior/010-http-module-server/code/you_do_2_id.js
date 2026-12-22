import { once } from "node:events";
import { createServer } from "node:http";

const tasks = new Map([[1, "Học http"], [2, "Học stream"]]);

const server = createServer((request, response) => {
  const { pathname } = new URL(request.url, "http://localhost");
  const match = pathname.match(/^\/tasks\/(\d+)$/);
  const title = match && tasks.get(Number(match[1]));
  if (!title) {
    response.writeHead(404).end("Không có");
    return;
  }
  response.end(title);
}).listen(0);

await once(server, "listening");
for (const path of ["/tasks/2", "/tasks/9"]) {
  const response = await fetch(`http://localhost:${server.address().port}${path}`);
  console.log(response.status, await response.text());
}
server.close();
