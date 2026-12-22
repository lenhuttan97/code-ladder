import old from "./app-old.cjs";
import { readdirSync } from "node:fs";

console.log(old.addTax(50000));
const files = readdirSync(import.meta.dirname).filter((name) => name.startsWith("price"));
console.log(files);
