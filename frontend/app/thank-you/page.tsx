import type { Metadata } from "next";
import Link from "next/link";
import { ArrowUpRight, CheckCircle2 } from "lucide-react";
import Navbar from "../components/site/Navbar";
import Footer from "../components/site/Footer";
import Breadcrumbs from "../components/site/Breadcrumbs";

export const metadata: Metadata = {
  title: "Thank you — Persona AI",
  description:
    "Thanks for reaching out to Persona AI. Our team replies within 24 hours.",
  alternates: { canonical: "/thank-you" },
};

export default function ThankYouPage() {
  return (
    <>
      <Navbar solid />
      <main className="relative overflow-hidden bg-ink-950">
        <div className="grid-bg pointer-events-none absolute inset-0 opacity-30 [mask-image:radial-gradient(ellipse_at_top,black,transparent_70%)]" />
        <section className="relative mx-auto max-w-3xl px-6 py-24 text-center sm:px-10 sm:py-32">
          <Breadcrumbs items={[{ label: "Home", href: "/" }, { label: "Thank you" }]} />
          <CheckCircle2 className="mx-auto mt-12 h-14 w-14 text-mint" />
          <h1 className="mt-6 font-podium text-[clamp(2.2rem,6vw,4rem)] uppercase leading-[0.95] tracking-tight text-white">
            Thank you.
          </h1>
          <p className="mx-auto mt-6 max-w-lg font-inter text-base leading-relaxed text-ink-400">
            We received your request. Our team replies within 24 hours, Monday to
            Saturday. In the meantime, create your account and upload your first
            recording.
          </p>
          <div className="mt-10 flex flex-wrap items-center justify-center gap-4">
            <Link
              href="/register"
              className="btn-shine flex items-center gap-2 rounded-xl bg-white px-7 py-3.5 font-inter text-xs font-semibold uppercase tracking-widest text-ink-950"
            >
              Create your avatar
              <ArrowUpRight className="h-4 w-4" />
            </Link>
            <Link
              href="/"
              className="rounded-xl border border-ink-600 px-7 py-3.5 font-inter text-xs uppercase tracking-widest text-white hover:bg-white/5"
            >
              Back home
            </Link>
          </div>
        </section>
      </main>
      <Footer />
    </>
  );
}
