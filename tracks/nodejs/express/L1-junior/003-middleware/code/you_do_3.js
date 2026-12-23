import express from "express";
import { demo } from "./serve.js";

const app = express();
const admin = express.Router();

admin.use((req, res, next) => {
  console.log(`  [admin] ${req.baseUrl} + ${req.path}`);
  next();
});
admin.get("/users", (req, res) => res.send("danh sách người dùng"));

app.use("/admin", admin);
app.get("/users", (req, res) => res.send("trang công khai"));

await demo(app, [
  ["GET", "/admin/users"],
  ["GET", "/users"],
]);
