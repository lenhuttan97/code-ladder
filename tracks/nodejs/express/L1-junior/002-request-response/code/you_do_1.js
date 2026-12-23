import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/sum", (req, res) => {
  const a = Number(req.query.a);
  const b = Number(req.query.b ?? 0);
  if (!Number.isFinite(a) || !Number.isFinite(b)) {
    res.status(400).json({ error: "NOT_A_NUMBER" });
    return;
  }
  res.json({ total: a + b });
});

await demo(app, [
  ["GET", "/sum?a=2&b=3"],
  ["GET", "/sum?a=2"],
  ["GET", "/sum?a=hai"],
]);
