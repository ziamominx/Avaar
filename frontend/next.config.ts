import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  distDir: process.env.AVAAR_STABLE === "1" ? ".studio" : ".next",
  // Keep Next.js's built-in dev tools button in the bottom-left corner.
  devIndicators: { position: "bottom-left" },
};

export default nextConfig;

