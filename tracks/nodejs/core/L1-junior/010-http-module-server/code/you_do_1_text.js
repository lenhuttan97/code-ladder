import { once } from "node:events";
import { createServer } from "node:http";

const server = createServer((request, response) => {
  const name = new URL(request.url, "http://localhost").searchParams.get("name") ?? "bạn";
  response.writeHead(200, { "Content-Type": "text/plain; charset=utf-8" });
  response.end(`Xin chào, ${name}`);
}).listen(0);

await once(server, "listening");
for (const query of ["?name=Lan", ""]) {
  const response = await fetch(`http://localhost:${server.address().port}/${query}`);
  console.log(await response.text());
}
server.close();
