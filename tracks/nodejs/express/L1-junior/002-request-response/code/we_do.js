import express from "express";
import { demo, json } from "./serve.js";

const app = express();
app.use(express.json());

app.put("/settings/:name", (req, res) => {
  res.json({ name: req.params.name, value: req.body.value });
});

await demo(app, [["PUT", "/settings/theme", json({ value: "dark" })]]);
