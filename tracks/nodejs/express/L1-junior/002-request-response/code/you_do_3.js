import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/report", (req, res) => {
  res.set("Cache-Control", "no-store").type("text/plain").send("id,title\n1,SQL");
});

await demo(app, [["GET", "/report"]]);
