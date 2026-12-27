import type { NextConfig } from "next";

const config: NextConfig = {
  output: "export",
  images: { unoptimized: true },
  // `next dev` would otherwise write an AGENTS.md into web/.
  agentRules: false,
  experimental: { agentUpgrade: false },
};

export default config;
