import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/", (req, res) => {
  res.status(400).send("thiếu tên"); // no return here
  try {
    res.send("xong");
  } catch (error) {
    console.log("lần gửi thứ hai:", error.code);
  }
});

await demo(app, [["GET", "/"]]);
