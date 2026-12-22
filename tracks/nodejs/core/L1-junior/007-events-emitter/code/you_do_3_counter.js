import { EventEmitter } from "node:events";

const counts = {};
const emitter = new EventEmitter();
for (const name of ["login", "logout"]) {
  emitter.on(name, () => {
    counts[name] = (counts[name] ?? 0) + 1;
  });
}
for (const name of ["login", "login", "logout"]) {
  emitter.emit(name);
}
console.log(counts);
