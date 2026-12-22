import { loadConfig } from "./config.js";

const good = { DATABASE_URL: "db", API_KEY: "k" };

function attempt(env) {
  try {
    return loadConfig(env).port;
  } catch (error) {
    return error.message;
  }
}

console.log(attempt({}));
console.log(attempt({ ...good, PORT: "tám nghìn" }));
console.log(attempt(good));
