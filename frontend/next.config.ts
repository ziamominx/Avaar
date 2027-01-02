import type { NextConfig } from "next";

// cache bust: ensure NEXT_PUBLIC_BACKEND_URL is inlined at build time
const nextConfig: NextConfig = {
  distDir: process.env.AVAAR_STABLE === "1" ? ".studio" : ".next",
  // Keep Next.js's built-in dev tools button in the bottom-left corner.
  devIndicators: { position: "bottom-left" },
  poweredByHeader: false,
  compress: true,
  productionBrowserSourceMaps: false,
  experimental: {
    optimizePackageImports: ["lucide-react"],
  },
  async headers() {
    return [
      {
        source: "/(.*)",
        headers: [
          { key: "X-Content-Type-Options", value: "nosniff" },
          { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
          { key: "X-Frame-Options", value: "SAMEORIGIN" },
          {
            key: "Permissions-Policy",
            value: "camera=(), microphone=(), geolocation=()",
          },
          {
            key: "Strict-Transport-Security",
            value: "max-age=63072000; includeSubDomains; preload",
          },
        ],
      },
    ];
  },
};

export default nextConfig;

