import { loadRules, planMoves } from "./organizer.js";

const moves = planMoves(["a.webp", "b.png"], loadRules({ ORGANIZE_IMAGES: ".webp" }));
console.log(...moves.map((move) => move.to));
