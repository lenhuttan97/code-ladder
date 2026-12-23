import path from "node:path";
import express from "express";
import { demo } from "./serve.js";

const app = express();
app.use(express.static(path.join(import.meta.dirname, "public")));
app.use((req, res, next) => {
  console.log(`  [log] ${req.path}`);
  next();
});
app.get("/", (req, res) => res.send("chủ"));

await demo(app, [
  ["GET", "/style.css"],
  ["GET", "/"],
]);
