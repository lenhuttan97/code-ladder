import express from "express";
import { demo } from "./serve.js";

const app = express();
const visits = {};

app.use((req, res, next) => {
  res.on("finish", () => {
    if (res.statusCode < 400) visits[req.path] = (visits[req.path] ?? 0) + 1;
  });
  next();
});
app.get("/", (req, res) => res.send("chủ"));
app.get("/stats", (req, res) => res.json(visits));

await demo(app, [
  ["GET", "/"],
  ["GET", "/"],
  ["GET", "/missing"],
  ["GET", "/stats"],
]);
