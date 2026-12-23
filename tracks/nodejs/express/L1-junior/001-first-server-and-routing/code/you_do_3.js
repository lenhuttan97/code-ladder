import express from "express";
import { demo } from "./serve.js";

const app = express();

app
  .route("/tasks")
  .get((req, res) => res.send("danh sách"))
  .post((req, res) => res.status(201).send("đã tạo"));

await demo(app, [
  ["GET", "/tasks"],
  ["POST", "/tasks"],
  ["PUT", "/tasks"],
]);
