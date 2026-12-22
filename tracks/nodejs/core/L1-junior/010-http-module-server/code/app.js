import { createServer } from "node:http";

const MAX_BODY = 1000;

class HttpError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

async function readJson(request) {
  const chunks = [];
  let size = 0;
  for await (const chunk of request) {
    size += chunk.length;
    if (size > MAX_BODY) throw new HttpError(413, "Nội dung quá lớn");
    chunks.push(chunk);
  }
  try {
    return JSON.parse(Buffer.concat(chunks).toString("utf8"));
  } catch {
    throw new HttpError(400, "JSON không hợp lệ");
  }
}

function sendJson(response, status, data) {
  response.writeHead(status, { "Content-Type": "application/json; charset=utf-8" });
  response.end(JSON.stringify(data));
}

export function createApp() {
  const tasks = [{ id: 1, title: "Học http" }];

  async function route(request, response) {
    const { pathname } = new URL(request.url, "http://localhost");
    if (pathname !== "/tasks") throw new HttpError(404, "Không tìm thấy");

    if (request.method === "GET") {
      sendJson(response, 200, tasks);
    } else if (request.method === "POST") {
      const { title } = (await readJson(request)) ?? {};
      if (typeof title !== "string" || title.trim() === "") {
        throw new HttpError(400, "Thiếu title");
      }
      const task = { id: tasks.length + 1, title: title.trim() };
      tasks.push(task);
      sendJson(response, 201, task);
    } else {
      throw new HttpError(405, "Phương thức không hỗ trợ");
    }
  }

  return createServer(async (request, response) => {
    try {
      await route(request, response);
    } catch (error) {
      if (!(error instanceof HttpError)) console.error(error);
      const status = error.status ?? 500;
      sendJson(response, status, { error: status === 500 ? "Lỗi máy chủ" : error.message });
    }
  });
}
