import path from "node:path";
import express from "express";
import { demo } from "./serve.js";

const app = express();
const publicDir = path.join(import.meta.dirname, "public");

app.use(express.static(publicDir));
app.use("/assets", express.static(publicDir, { maxAge: "1h" }));

app.get("/api/status", (req, res) => res.json({ ok: true }));

await demo(app, [
  ["GET", "/"],
  ["GET", "/css/site.css"],
  ["GET", "/assets/css/site.css"],
  ["GET", "/.secret"],
  ["GET", "/..%2fapp.js"],
  ["GET", "/api/status"],
]);
