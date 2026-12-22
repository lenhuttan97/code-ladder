import { once } from "node:events";
import { createServer } from "node:http";
import { setTimeout as sleep } from "node:timers/promises";

const WEATHER = {
  hue: { city: "Huế", celsius: 31 },
  vinh: { city: "Vinh", celsius: 33 },
};

/** Start a small API on a free port, used only by this lesson. */
export async function startFakeApi() {
  let flakyCalls = 0;

  const server = createServer(async (request, response) => {
    const url = new URL(request.url, "http://localhost");
    const send = (status, data) => {
      response.writeHead(status, { "Content-Type": "application/json", Connection: "close" });
      response.end(JSON.stringify(data));
    };
    if (url.pathname === "/weather") {
      const found = WEATHER[url.searchParams.get("city")];
      send(found ? 200 : 404, found ?? { error: "không có thành phố này" });
    } else if (url.pathname === "/slow") {
      await sleep(400);
      send(200, {});
    } else if (url.pathname === "/wait") {
      await sleep(100);
      send(200, {});
    } else if (url.pathname === "/flaky") {
      flakyCalls++;
      send(flakyCalls < 3 ? 503 : 200, { status: flakyCalls < 3 ? "bận" : "ok" });
    } else if (url.pathname === "/echo") {
      let text = "";
      for await (const chunk of request.setEncoding("utf8")) text += chunk;
      send(200, JSON.parse(text));
    } else {
      send(404, { error: "không có đường dẫn này" });
    }
  }).listen(0);

  await once(server, "listening");
  return {
    url: `http://localhost:${server.address().port}`,
    close() {
      server.close();
      server.closeAllConnections();
    },
  };
}
