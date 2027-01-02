"use client";

import Link from "next/link";
import { ArrowUpRight } from "lucide-react";

export default function StickyCTA() {
  return (
    <div className="fixed inset-x-0 bottom-0 z-40 border-t border-white/10 bg-ink-950/95 px-4 py-3 backdrop-blur-xl md:hidden">
      <div className="mx-auto flex max-w-md items-center gap-3">
        <div className="min-w-0 flex-1">
          <div className="font-inter text-[10px] uppercase tracking-[0.25em] text-ink-500">
            Persona AI
          </div>
          <div className="truncate font-inter text-sm text-white">
            Film once. Speak forever.
          </div>
        </div>
        <Link
          href="/register"
          className="btn-shine flex shrink-0 items-center gap-2 rounded-xl bg-white px-5 py-3 font-inter text-[11px] font-semibold uppercase tracking-widest text-ink-950"
        >
          Get started
          <ArrowUpRight className="h-3.5 w-3.5" />
        </Link>
      </div>
    </div>
  );
}
