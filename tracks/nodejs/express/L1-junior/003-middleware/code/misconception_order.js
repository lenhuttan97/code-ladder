import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/", (req, res) => res.send("trang chủ"));
app.use((req, res, next) => {
  console.log("  [log] chỉ chạy khi chưa route nào trả lời");
  next();
});

await demo(app, [
  ["GET", "/"],
  ["GET", "/other"],
]);
