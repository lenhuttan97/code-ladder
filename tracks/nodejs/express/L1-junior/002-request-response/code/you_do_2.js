import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/search", (req, res) => {
  const tags = [req.query.tag ?? []].flat(); // one value, many values or none
  res.json(tags.map((t) => t.toLowerCase()));
});

await demo(app, [
  ["GET", "/search"],
  ["GET", "/search?tag=SQL"],
  ["GET", "/search?tag=SQL&tag=Git"],
]);
