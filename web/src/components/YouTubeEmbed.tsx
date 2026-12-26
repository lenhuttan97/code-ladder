"use client";

import { useState } from "react";
import { vi } from "../messages/vi";

export function YouTubeEmbed({ id }: { id: string }) {
  const [playing, setPlaying] = useState(false);
  return (
    <div className="video">
      {playing ? (
        <iframe
          src={`https://www.youtube-nocookie.com/embed/${id}?autoplay=1`}
          title={vi.playVideo}
          allow="autoplay; encrypted-media; picture-in-picture"
          allowFullScreen
        />
      ) : (
        <button type="button" onClick={() => setPlaying(true)}>▶ {vi.playVideo}</button>
      )}
    </div>
  );
}
