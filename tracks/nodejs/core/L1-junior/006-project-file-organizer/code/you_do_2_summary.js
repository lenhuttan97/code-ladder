import { loadRules, planMoves } from "./organizer.js";

function summarize(moves) {
  const counts = {};
  for (const { to } of moves) {
    counts[to] = (counts[to] ?? 0) + 1;
  }
  return counts;
}

console.log(summarize(planMoves(["a.jpg", "b.png", "c.zip"], loadRules({}))));
