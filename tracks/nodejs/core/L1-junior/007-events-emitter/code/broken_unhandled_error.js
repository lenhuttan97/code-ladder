import { EventEmitter } from "node:events";

const connection = new EventEmitter();
connection.emit("error", new Error("mất kết nối"));
console.log("dòng này không chạy");
