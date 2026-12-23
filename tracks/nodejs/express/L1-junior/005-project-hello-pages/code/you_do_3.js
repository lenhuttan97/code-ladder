import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/", (req, res) => res.send("chủ"));
app.use((req, res) => res.status(404).json({ error: "NOT_FOUND", path: req.path }));

await demo(app, [["GET", "/a/b"]]);
