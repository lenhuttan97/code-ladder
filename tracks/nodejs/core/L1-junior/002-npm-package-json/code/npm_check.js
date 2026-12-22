import { execSync } from "node:child_process";

console.log(execSync("npm run --silent check", { encoding: "utf8" }).trim());
