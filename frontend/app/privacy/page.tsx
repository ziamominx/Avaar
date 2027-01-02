import type { Metadata } from "next";
import Link from "next/link";
import { Mail } from "lucide-react";
import Navbar from "../components/site/Navbar";
import Footer from "../components/site/Footer";
import Breadcrumbs from "../components/site/Breadcrumbs";
import { ENTERPRISE_EMAIL } from "../lib/plans";

export const metadata: Metadata = {
  title: "Privacy Policy — Persona AI",
  description:
    "How Persona AI handles your recordings, face and voice data, account details, and your rights.",
  alternates: { canonical: "/privacy" },
};

const SECTIONS = [
  {
    title: "What we collect",
    body: "We collect the account details you give us (name, email), the recordings you upload, and the scripts and videos you generate. We also store basic usage data such as render history and minutes used.",
  },
  {
    title: "How we use it",
    body: "Your recordings are used only to build your persona (face and voice) and to generate the videos you ask for. We do not use your uploads to train shared public models. Your videos belong to you.",
  },
  {
    title: "Where data is stored",
    body: "In this draft, demo account data and saved persona keys stay in your browser's local storage on your device. Render jobs and generated files are processed on our GPU backend (Modal) and stored in job volumes tied to your job ID.",
  },
  {
    title: "Sharing",
    body: "We do not sell your data. We share data only with the infrastructure providers that run the service (hosting and GPU compute) and only as needed to deliver it.",
  },
  {
    title: "Retention and deletion",
    body: "You can delete a saved avatar from the studio at any time. To request deletion of an account or generated job data, email us and we will remove it.",
  },
  {
    title: "Your rights",
    body: "You can ask for a copy of your data, ask us to correct it, or ask us to delete it. You can also withdraw consent for a persona at any time.",
  },
  {
    title: "Consent and likeness",
    body: "Upload only footage of yourself, or footage you have explicit written permission to clone. Creating an avatar of another person without consent violates our terms and the account will be terminated.",
  },
  {
    title: "Contact",
    body: `Questions about privacy? Email ${ENTERPRISE_EMAIL} and we reply within 24 hours, Monday to Saturday.`,
  },
];

export default function PrivacyPage() {
  return (
    <>
      <Navbar solid />
      <main className="relative overflow-hidden bg-ink-950">
        <div className="grid-bg pointer-events-none absolute inset-0 opacity-30 [mask-image:radial-gradient(ellipse_at_top,black,transparent_70%)]" />
        <section className="relative mx-auto max-w-3xl px-6 pb-24 pt-12 sm:px-10 sm:pt-16">
          <Breadcrumbs items={[{ label: "Home", href: "/" }, { label: "Privacy Policy" }]} />
          <h1 className="mt-10 font-podium text-[clamp(2.2rem,6vw,4rem)] uppercase leading-[0.95] tracking-tight text-white">
            Privacy Policy
          </h1>
          <p className="mt-4 font-inter text-sm text-ink-500">
            Last updated: {new Date().getFullYear()}
          </p>
          <p className="mt-8 font-inter text-base leading-relaxed text-ink-300">
            Persona AI is built by Abhishek and Zia. This policy explains what we
            collect, why, and the choices you have. It applies to this website and
            the studio.
          </p>

          <div className="mt-12 flex flex-col gap-10">
            {SECTIONS.map((section) => (
              <section key={section.title}>
                <h2 className="font-inter text-lg font-semibold text-white">
                  {section.title}
                </h2>
                <p className="mt-3 font-inter text-sm leading-relaxed text-ink-400">
                  {section.body}
                </p>
              </section>
            ))}
          </div>

          <div className="mt-14 flex flex-wrap items-center gap-4 rounded-2xl border border-ink-800 bg-ink-900/60 p-6">
            <Mail className="h-5 w-5 text-accent-bright" />
            <a
              href={`mailto:${ENTERPRISE_EMAIL}`}
              className="break-all font-inter text-sm text-ink-200 hover:text-white"
            >
              {ENTERPRISE_EMAIL}
            </a>
            <Link
              href="/"
              className="ml-auto font-inter text-xs font-semibold uppercase tracking-widest text-accent-bright hover:text-white"
            >
              Back to home →
            </Link>
          </div>
        </section>
      </main>
      <Footer />
    </>
  );
}
