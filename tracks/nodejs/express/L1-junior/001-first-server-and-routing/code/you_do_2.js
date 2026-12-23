import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/docs/*path", (req, res) => {
  res.json(req.params.path);
});

await demo(app, [
  ["GET", "/docs/guide/routing/basic"],
  ["GET", "/docs"],
]);
