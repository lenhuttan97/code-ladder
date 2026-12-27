const LOGOS = new Set(["java", "python", "nodejs"]);

const LINES: Record<string, string> = {
  database: "M4 6c0-1.7 3.6-3 8-3s8 1.3 8 3-3.6 3-8 3-8-1.3-8-3Zm0 0v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3",
  queue: "M3 8h5v8H3zM10 8h5v8h-5zM17 8h4v8h-4z",
  react: "M12 10.5a1.5 1.5 0 1 0 0 3 1.5 1.5 0 0 0 0-3ZM2 12c0-2 4.5-3.7 10-3.7S22 10 22 12s-4.500 3.700-10 3.700S2 14 2 12Zm5-8.700c1.700-1 5.500 2 8.200 6.800s3.500 9.600 1.800 10.600-5.500-2-8.200-6.800S5.300 4.300 7 3.300Zm10 0c-1.700-1-5.500 2-8.200 6.800S5.300 19.700 7 20.700s5.500-2 8.200-6.800S18.700 4.300 17 3.300Z",
  "react-native": "M7 2h10a1 1 0 0 1 1 1v18a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V3a1 1 0 0 1 1-1Zm3 17h4",
  llm: "M12 3l2 6 6 3-6 3-2 6-2-6-6-3 6-3z",
  dsa: "M12 4v5M12 9l-6 6M12 9l6 6M10 2h4v4h-4zM4 15h4v4H4zM16 15h4v4h-4z",
  git: "M7 4v16M7 8c0 5 10 1 10 8M5 4h4M5 20h4M15 16h4",
};

export function GroupIcon({ group }: { group: string }) {
  if (LOGOS.has(group)) return <img src={`/icons/${group}.svg`} alt="" width={20} height={20} />;
  return (
    <svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round">
      <path d={LINES[group]} />
    </svg>
  );
}
