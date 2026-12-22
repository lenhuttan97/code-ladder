import { once } from "node:events";
import { request } from "node:http";
import { createStaticServer } from "./static-server.js";

const server = createStaticServer("public").listen(0);
await once(server, "listening");
const { port } = server.address();

// http.request sends the path as written; fetch would clean up "..".
async function get(path, method = "GET") {
  const [response] = await once(request({ port, path, method }).end(), "response");
  let size = 0;
  for await (const chunk of response) size += chunk.length;
  console.log(method, path, response.statusCode, response.headers["content-type"], size);
}

await get("/");
await get("/style.css");
await get("/style.css?v=2", "HEAD");
await get("/khong-co.html");
await get("/../package.json");
await get("/..%2fpackage.json");
await get("/%");
await get("/", "POST");
server.close();
