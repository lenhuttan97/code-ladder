import express from "express";
import { demo } from "./serve.js";

const app = express();

app.use((req, res, next) => {
  if (req.path !== "/" && req.path.endsWith("/")) {
    res.redirect(301, req.path.replace(/\/+$/, "") || "/");
    return;
  }
  next();
});
app.get("/about", (req, res) => res.send("giới thiệu"));

await demo(app, [
  ["GET", "/about/", { redirect: "manual" }],
  ["GET", "/about"],
]);
