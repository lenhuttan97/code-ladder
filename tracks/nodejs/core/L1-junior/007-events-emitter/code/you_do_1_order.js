import { EventEmitter } from "node:events";

const letters = [];
const emitter = new EventEmitter();
emitter.on("go", () => letters.push("A"));
emitter.on("go", () => letters.push("B"));
emitter.emit("go");
letters.push("C");
console.log(...letters);
