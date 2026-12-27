const YOUTUBE_HOSTS = new Set(["youtube.com", "www.youtube.com", "m.youtube.com"]);
const TIKTOK_HOSTS = new Set(["tiktok.com", "www.tiktok.com", "vm.tiktok.com"]);

export function youtubeId(url: string | null): string | null {
  if (url === null) return null;
  const { hostname, pathname, searchParams } = parse(url);
  let id: string | null | undefined;
  if (hostname === "youtu.be") id = pathname.slice(1);
  else if (YOUTUBE_HOSTS.has(hostname)) id = searchParams.get("v") ?? /^\/(?:shorts|embed)\/([^/]+)/.exec(pathname)?.[1];
  if (!id || !/^[\w-]{11}$/.test(id)) throw new Error(`Not a YouTube video link: ${url}`);
  return id;
}

export function tiktokUrl(url: string | null): string | null {
  if (url === null) return null;
  const { protocol, hostname } = parse(url);
  if (protocol !== "https:" || !TIKTOK_HOSTS.has(hostname)) throw new Error(`Not a TikTok link: ${url}`);
  return url;
}

function parse(url: string): URL {
  if (!URL.canParse(url)) throw new Error(`Not a video link: ${url}`);
  return new URL(url);
}
