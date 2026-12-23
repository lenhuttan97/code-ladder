import express from "express";
import { demo } from "./serve.js";

const app = express();
const counts = new Map();

const count = (name) => (req, res, next) => {
  counts.set(name, (counts.get(name) ?? 0) + 1);
  next();
};

app.get("/a", count("a"), (req, res) => res.send("a"));
app.get("/b", count("b"), (req, res) => res.send("b"));
app.get("/stats", (req, res) => res.json(Object.fromEntries(counts)));

await demo(app, [
  ["GET", "/a"],
  ["GET", "/a"],
  ["GET", "/b"],
  ["GET", "/stats"],
]);
