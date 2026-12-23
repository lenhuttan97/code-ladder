import express from "express";
import { demo } from "./serve.js";

const app = express();

app.get("/sum", (req, res) => res.send(req.query.a + req.query.b));
app.get("/upper", (req, res) => res.send(req.query.name.toUpperCase()));

console.error = () => {}; // Express prints the stack of the failing request here

await demo(app, [
  ["GET", "/sum?a=1&b=2"],
  ["GET", "/upper?name=a&name=b"],
]);
