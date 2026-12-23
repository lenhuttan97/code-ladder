import { readFile } from "node:fs/promises";
import path from "node:path";
import express from "express";
import { demo } from "./serve.js";

const escape = (text) =>
  String(text).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

const app = express();
app.engine("tpl", async (file, options, done) => {
  const template = await readFile(file, "utf8");
  done(null, template.replace(/\{\{(\w+)\}\}/g, (_, key) => escape(options[key] ?? "")));
});
app.set("views", path.join(import.meta.dirname, "views"));
app.set("view engine", "tpl");

app.get("/hello", (req, res) => res.render("hello", { name: req.query.name ?? "bạn" }));

await demo(app, [
  ["GET", "/hello?name=Code%20Ladder"],
  ["GET", "/hello?name=%3Cscript%3E"],
]);
