import { basename } from "node:path";
import { addTax, TAX_PERCENT } from "./price.js";

console.log(`Thuế ${TAX_PERCENT}%:`, addTax(100000));
console.log("File:", basename(import.meta.filename));
