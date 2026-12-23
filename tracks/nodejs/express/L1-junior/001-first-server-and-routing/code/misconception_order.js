import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/books/:id", (req, res) => res.send(`sách số ${req.params.id}`));
app.get("/books/new", (req, res) => res.send("form thêm sách")); // never reached

await demo(app, [["GET", "/books/new"]]);
