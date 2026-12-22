import { getJson } from "./client.js";
import { startFakeApi } from "./fake-api.js";

const api = await startFakeApi();

async function show(path, options) {
  try {
    const { city, celsius } = await getJson(api.url + path, options);
    console.log(`${city}: ${celsius} độ`);
  } catch (error) {
    console.log(error.message);
  }
}

await show("/weather?city=hue");
await show("/weather?city=atlantis");
await show("/slow", { timeout: 50 });
api.close();
await show("/weather?city=hue");
