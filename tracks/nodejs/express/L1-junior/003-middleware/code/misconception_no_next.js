import express from "express";
import { demo } from "./serve.js";

const app = express();

app.use((req, res, next) => {
  console.log("  [log] đã ghi"); // next() is missing
});
app.get("/", (req, res) => res.send("trang chủ"));

try {
  await demo(app, [["GET", "/"]]);
} catch (error) {
  console.log(`GET / -> ${error.name}`);
  process.exit(0);
}
