import Link from "next/link";
import { ArrowLeft, Home } from "lucide-react";

export default function NotFound() {
  return (
    <main className="relative flex min-h-screen flex-col items-center justify-center overflow-hidden bg-ink-950 px-6 text-center">
      <div className="grid-bg pointer-events-none absolute inset-0 opacity-30 [mask-image:radial-gradient(ellipse_at_center,black,transparent_70%)]" />
      <div className="relative">
        <div className="font-podium text-2xl font-bold uppercase tracking-wider text-white">
          Persona AI
        </div>
        <div className="mt-2 font-inter text-[10px] uppercase tracking-[0.28em] text-ink-500">
          by Abhishek &amp; Zia
        </div>

        <p className="mt-12 font-podium text-[clamp(4rem,18vw,10rem)] leading-none text-accent-bright">
          404
        </p>
        <h1 className="mt-4 font-podium text-[clamp(1.6rem,4vw,2.6rem)] uppercase tracking-tight text-white">
          This page took a different take.
        </h1>
        <p className="mx-auto mt-4 max-w-md font-inter text-sm leading-relaxed text-ink-400">
          The page you are looking for does not exist, or it moved. Head back to
          the studio and keep creating.
        </p>

        <div className="mt-10 flex flex-wrap items-center justify-center gap-4">
          <Link
            href="/"
            className="btn-shine flex items-center gap-2 rounded-xl bg-white px-7 py-3.5 font-inter text-xs font-semibold uppercase tracking-widest text-ink-950"
          >
            <Home className="h-4 w-4" />
            Back home
          </Link>
          <Link
            href="/dashboard"
            className="flex items-center gap-2 rounded-xl border border-ink-600 px-7 py-3.5 font-inter text-xs uppercase tracking-widest text-white hover:bg-white/5"
          >
            <ArrowLeft className="h-4 w-4" />
            Open studio
          </Link>
        </div>
      </div>
    </main>
  );
}
