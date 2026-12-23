import path from "node:path";
import express from "express";
import { demo } from "./serve.js";

const app = express();
const publicDir = path.join(import.meta.dirname, "public");

app.use(express.static(publicDir, { index: false }));
app.use((req, res) => res.status(404).send("không tìm thấy"));

await demo(app, [
  ["GET", "/"],
  ["GET", "/index.html"],
]);
