import express from "express";
import { demo } from "./serve.js";

const app = express();
let last = 0;

app.use((req, res, next) => {
  req.id = ++last;
  res.set("X-Request-Id", String(req.id));
  next();
});

app.get("/", (req, res) => res.send(`request số ${req.id}`));

await demo(app, [
  ["GET", "/"],
  ["GET", "/"],
]);
