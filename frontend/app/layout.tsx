import type { Metadata } from "next";

import "./globals.css";
import { SessionProvider } from "./lib/session";
import DevMark from "./components/DevMark";

const SITE_URL =
  process.env.NEXT_PUBLIC_SITE_URL ?? "https://avaar-delta.vercel.app";

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: "Persona AI — India's only AI Avatar Studio | by Abhishek & Zia",
  description:
    "Persona AI turns one recording of you into an unlimited AI avatar. Clone your voice, re-script your video, and publish in 12 languages. Built in India by Abhishek & Zia.",
  alternates: { canonical: "/" },
  robots: {
    index: true,
    follow: true,
    googleBot: { index: true, follow: true },
  },
  openGraph: {
    type: "website",
    siteName: "Persona AI",
    title: "Persona AI — India's only AI Avatar Studio",
    description:
      "Clone your face and voice from one recording, then generate video in 12 languages from text.",
    url: "/",
    locale: "en_IN",
  },
  twitter: {
    card: "summary_large_image",
    title: "Persona AI — India's only AI Avatar Studio",
    description:
      "Clone your face and voice from one recording, then generate video in 12 languages from text.",
  },
};

const STRUCTURED_DATA = {
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      name: "Persona AI",
      url: SITE_URL,
      email: "zia.ur.rehman.momin@gmail.com",
      founders: [
        { "@type": "Person", name: "Abhishek Nair" },
        { "@type": "Person", name: "Zia Sajeed Momin" },
      ],
    },
    {
      "@type": "WebSite",
      name: "Persona AI",
      url: SITE_URL,
    },
  ],
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className={`h-full antialiased`}>
      <head>
        {/* Display face for the wordmark + headings (spec'd font, hosted CDN) */}
        <link rel="preconnect" href="https://db.onlinewebfonts.com" crossOrigin="anonymous" />
        <link
          rel="stylesheet"
          href="https://db.onlinewebfonts.com/c/8b75d9dcff6a48c35a46656192adf019?family=FSP+DEMO+-+PODIUM+Sharp+4.11"
        />
        {/* Scroll-reveal is JS-driven — without it, show the content outright */}
        <noscript>
          <style>{`.reveal{opacity:1 !important;transform:none !important}`}</style>
        </noscript>
        <script
          type="application/ld+json"
          dangerouslySetInnerHTML={{ __html: JSON.stringify(STRUCTURED_DATA) }}
        />
      </head>
      <body className="min-h-full flex flex-col bg-ink-950">
        <SessionProvider>{children}</SessionProvider>
        {process.env.NODE_ENV === "development" && <DevMark />}

      </body>
    </html>
  );
}

