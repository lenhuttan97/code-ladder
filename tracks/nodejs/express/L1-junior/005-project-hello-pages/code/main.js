import { createApp } from "./app.js";
import { demo } from "./serve.js";

await demo(createApp((line) => console.log(`  [log] ${line}`)), [
  ["GET", "/team/code_ladder"],
  ["GET", "/team/x"],
  ["GET", "/style.css"],
]);
