import { getJson } from "./client.js";
import { startFakeApi } from "./fake-api.js";

const api = await startFakeApi();
const cities = ["hue", "atlantis", "vinh"];

const results = await Promise.allSettled(
  cities.map((city) => getJson(`${api.url}/weather?city=${encodeURIComponent(city)}`)),
);
for (const [i, result] of results.entries()) {
  if (result.status === "fulfilled") {
    console.log(result.value.city, result.value.celsius);
  } else {
    console.log(cities[i], "-", result.reason.message);
  }
}
api.close();
