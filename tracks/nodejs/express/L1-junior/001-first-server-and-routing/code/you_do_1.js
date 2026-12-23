import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/greet{/:name}", (req, res) => {
  res.send(`Chào ${req.params.name ?? "bạn"}`);
});

await demo(app, [
  ["GET", "/greet"],
  ["GET", "/greet/Code%20Ladder"],
]);
