import express from "express";
import { demo, json } from "./serve.js";

const app = express();
app.use(express.json()); // fills req.body for JSON requests

const tasks = [{ id: 1, title: "học Express", done: false }];

app.get("/tasks", (req, res) => {
  const done = req.query.done; // a string such as "true", or undefined
  res.json(done === undefined ? tasks : tasks.filter((t) => String(t.done) === done));
});

app.post("/tasks", (req, res) => {
  const title = req.body?.title;
  if (typeof title !== "string" || title.trim() === "") {
    res.status(400).json({ error: "TITLE_REQUIRED" });
    return;
  }
  const task = { id: tasks.length + 1, title: title.trim(), done: false };
  tasks.push(task);
  res.status(201).location(`/tasks/${task.id}`).json(task);
});

await demo(app, [
  ["GET", "/tasks?done=false"],
  ["POST", "/tasks", json({ title: "  viết test " })],
  ["POST", "/tasks", json({})],
  ["POST", "/tasks"],
  ["POST", "/tasks", { headers: { "content-type": "application/json" }, body: "{" }],
]);
