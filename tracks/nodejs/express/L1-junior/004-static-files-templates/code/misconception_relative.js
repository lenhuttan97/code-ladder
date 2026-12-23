import express from "express";
import { demo } from "./serve.js";

function createApp() {
  const app = express();
  app.use(express.static("public")); // relative to the folder you run node from
  return app;
}

console.log("chạy trong thư mục dự án:");
await demo(createApp(), [["GET", "/css/site.css"]]);
process.chdir("views");
console.log("chạy từ thư mục khác:");
await demo(createApp(), [["GET", "/css/site.css"]]);
