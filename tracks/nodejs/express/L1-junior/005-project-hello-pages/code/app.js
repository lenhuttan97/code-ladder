import path from "node:path";
import express from "express";

const team = [
  { id: "code_ladder", name: "Code Ladder", role: "tác giả" },
  { id: "b", name: "B", role: "người góp ý" },
];

const escape = (text) => String(text).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const page = (title, body) =>
  `<!doctype html><meta charset="utf-8"><link rel="stylesheet" href="/style.css"><title>${escape(title)}</title>${body}`;

export function createApp(log = console.log) {
  const app = express();

  app.use((req, res, next) => {
    const started = process.hrtime.bigint();
    res.on("finish", () => {
      const ms = Number(process.hrtime.bigint() - started) / 1e6;
      log(`${req.method} ${req.originalUrl} ${res.statusCode}${ms < 1000 ? "" : " chậm"}`);
    });
    next();
  });
  app.use(express.static(path.join(import.meta.dirname, "public")));

  app.get("/", (req, res) => res.send(page("Giới thiệu", "<h1>Code Ladder</h1>")));
  app.get("/team", (req, res) => {
    const items = team.map((m) => `<li><a href="/team/${m.id}">${escape(m.name)}</a></li>`).join("");
    res.send(page("Nhóm", `<ul>${items}</ul>`));
  });
  app.get("/team/:id", (req, res) => {
    const member = team.find((m) => m.id === req.params.id);
    if (!member) {
      res.status(404).send(page("Không thấy", "<h1>404</h1>"));
      return;
    }
    res.send(page(member.name, `<h1>${escape(member.name)}</h1><p>${escape(member.role)}</p>`));
  });

  return app;
}
