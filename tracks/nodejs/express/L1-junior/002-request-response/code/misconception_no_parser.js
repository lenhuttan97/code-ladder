import express from "express";
import { demo, json } from "./serve.js";

const app = express();

app.post("/tasks", (req, res) => {
  res.send(`req.body = ${req.body}`);
});

await demo(app, [["POST", "/tasks", json({ title: "x" })]]);
