import { describe, expect, it } from "vitest";
import { tiktokUrl, youtubeId } from "../src/lib/video";

describe("video links", () => {
  it.each([
    "https://youtu.be/abc123DEF45",
    "https://www.youtube.com/watch?v=abc123DEF45&t=3",
    "https://youtube.com/shorts/abc123DEF45",
    "https://www.youtube.com/embed/abc123DEF45",
  ])("reads the id from %s", (url) => {
    expect(youtubeId(url)).toBe("abc123DEF45");
  });

  it("returns null without a link", () => {
    expect(youtubeId(null)).toBeNull();
    expect(tiktokUrl(null)).toBeNull();
  });

  it("rejects another host or a bad id", () => {
    expect(() => youtubeId("https://vimeo.com/abc123DEF45")).toThrow();
    expect(() => youtubeId("https://youtu.be/short")).toThrow();
    expect(() => youtubeId("not a url")).toThrow();
    expect(() => tiktokUrl("https://tiktok.example.com/@a/video/1")).toThrow();
    expect(() => tiktokUrl("javascript:alert(1)")).toThrow();
  });

  it("keeps a TikTok link", () => {
    expect(tiktokUrl("https://www.tiktok.com/@a/video/1")).toBe("https://www.tiktok.com/@a/video/1");
  });
});
