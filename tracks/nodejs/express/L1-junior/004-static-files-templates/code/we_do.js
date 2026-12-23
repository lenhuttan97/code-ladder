import path from "node:path";
import express from "express";
import { demo } from "./serve.js";

const app = express();
app.use("/static", express.static(path.join(import.meta.dirname, "public")));

await demo(app, [
  ["GET", "/static/css/site.css"],
  ["GET", "/css/site.css"],
]);
