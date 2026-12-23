import express from "express";
import { demo } from "./serve.js";

const app = express();
const books = [
  { id: 1, title: "Học SQL", author: "Code Ladder" },
  { id: 2, title: "Học Git", author: "B" },
];

app.get("/", (req, res) => {
  res.send("Trang chủ");
});

app.get("/books", (req, res) => {
  const { author } = req.query; // ?author=...
  res.json(books.filter((book) => !author || book.author === author));
});

app.get("/books/:id", (req, res) => {
  const book = books.find((b) => b.id === Number(req.params.id)); // params are strings
  if (!book) {
    res.status(404).send("không có sách này");
    return;
  }
  res.json(book);
});

app.delete("/books/:id", (req, res) => {
  res.status(204).end();
});

await demo(app, [
  ["GET", "/"],
  ["GET", "/books?author=B"],
  ["GET", "/books/1"],
  ["GET", "/books/99"],
  ["DELETE", "/books/1"],
  ["POST", "/books"],
]);
