import { once } from "node:events";
import { createServer } from "node:http";

const titles = ["Học HTTP", "Học stream", "Đọc tài liệu http"];

const server = createServer((request, response) => {
  const url = new URL(request.url, "http://localhost");
  const q = url.searchParams.get("q");
  if (!q) {
    response.writeHead(400).end("Thiếu q");
    return;
  }
  const found = titles.filter((title) => title.toLowerCase().includes(q.toLowerCase()));
  response.end(JSON.stringify(found));
}).listen(0);

await once(server, "listening");
const base = `http://localhost:${server.address().port}`;
for (const query of ["?q=http", "?q=t%C3%A0i", ""]) {
  const response = await fetch(`${base}/search${query}`);
  console.log(response.status, await response.text());
}
server.close();
