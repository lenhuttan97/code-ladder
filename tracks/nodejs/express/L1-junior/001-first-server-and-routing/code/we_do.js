import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/add/:a/:b", (req, res) => {
  const total = Number(req.params.a) + Number(req.params.b);
  res.send(`tổng: ${total}`);
});

await demo(app, [["GET", "/add/2/3"]]);
