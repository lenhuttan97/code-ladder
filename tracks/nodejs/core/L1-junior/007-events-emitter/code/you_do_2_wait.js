import { EventEmitter, once } from "node:events";

const server = new EventEmitter();
setTimeout(() => server.emit("ready", "cổng 3000"), 10);
const [message] = await once(server, "ready");
console.log(message);
