import { startFakeApi } from "./fake-api.js";

const api = await startFakeApi();
const response = await fetch(`${api.url}/weather?city=atlantis`);
const data = await response.json();
console.log(`${data.city}: ${data.celsius} độ`);
api.close();
