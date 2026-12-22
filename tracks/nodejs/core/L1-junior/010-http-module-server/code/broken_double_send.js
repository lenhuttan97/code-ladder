import { ServerResponse } from "node:http";

const response = new ServerResponse({ method: "GET" });
response.writeHead(400).end("Thiếu q");
response.writeHead(200);
