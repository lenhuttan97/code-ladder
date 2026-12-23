import express from "express";
import { demo, json } from "./serve.js";

const app = express();

function requireJson(req, res, next) {
  if (!req.is("application/json")) {
    res.status(415).json({ error: "JSON_REQUIRED" });
    return;
  }
  next();
}

app.post("/notes", requireJson, express.json(), (req, res) => res.status(201).json(req.body));

await demo(app, [
  ["POST", "/notes", json({ text: "mua sữa" })],
  ["POST", "/notes", { headers: { "content-type": "text/plain" }, body: "mua sữa" }],
]);
