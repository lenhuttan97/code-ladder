import { loadConfig } from "./config.js";

const config = loadConfig(process.env);
console.log("Cổng:", config.port + 1, "là cổng kế tiếp");
console.log("Debug:", config.debug);
console.log("Khóa API:", config.apiKey.slice(0, 3) + "***");
