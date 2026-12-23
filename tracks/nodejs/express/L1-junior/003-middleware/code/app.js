import express from "express";
import { demo } from "./serve.js";

const app = express();

app.use((req, res, next) => {
  console.log(`  [log] ${req.method} ${req.path}`);
  next();
});

function requireKey(req, res, next) {
  if (req.get("x-api-key") !== "demo-key") {
    res.status(401).json({ error: "NO_KEY" });
    return; // answered: do not call next()
  }
  req.user = "Code Ladder";
  next();
}

app.get("/public", (req, res) => res.send("ai cũng xem được"));
app.get("/private", requireKey, (req, res) => res.send(`xin chào ${req.user}`));

await demo(app, [
  ["GET", "/public"],
  ["GET", "/private"],
  ["GET", "/private", { headers: { "x-api-key": "demo-key" } }],
  ["GET", "/missing"],
]);
