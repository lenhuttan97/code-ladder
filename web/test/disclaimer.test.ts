import { expect, it } from "vitest";
import { decideDisclaimer } from "../src/lib/disclaimer";

it.each([
  ["first visit", "navigate", "", false, false, true],
  ["from youtube again", "navigate", "https://www.youtube.com/", true, true, true],
  ["reload after accept", "reload", "https://www.youtube.com/", true, false, false],
  ["back after accept", "back_forward", "https://www.google.com/", true, false, false],
  ["reload before accept", "reload", "https://www.youtube.com/", false, false, true],
  ["internal link in a new tab", "navigate", "https://site.example/java/core", true, false, false],
  ["direct visit with cookie", "navigate", "", true, false, false],
  ["unparsable referrer", "navigate", "not a url", true, false, false],
])("%s", (_, navigationType, referrer, acknowledged, clear, show) => {
  expect(decideDisclaimer({ navigationType, referrer, host: "site.example", acknowledged })).toEqual({ clear, show });
});
