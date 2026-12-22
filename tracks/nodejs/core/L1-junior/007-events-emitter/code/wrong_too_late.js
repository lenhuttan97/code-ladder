import { EventEmitter } from "node:events";

const app = new EventEmitter();
console.log("Có người nghe:", app.emit("ready"));
app.on("ready", () => console.log("sẵn sàng"));
