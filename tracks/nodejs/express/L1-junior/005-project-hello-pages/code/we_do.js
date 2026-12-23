import express from "express";
import { demo } from "./serve.js";

const app = express();
const pages = { about: "Về chúng tôi", contact: "Liên hệ: codeladder@example.com" };

app.get("/:page", (req, res, next) => {
  const text = Object.hasOwn(pages, req.params.page) ? pages[req.params.page] : undefined;
  if (!text) {
    next(); // let a later handler answer
    return;
  }
  res.send(text);
});
app.use((req, res) => res.status(404).send("không có trang này"));

await demo(app, [
  ["GET", "/contact"],
  ["GET", "/constructor"],
]);
