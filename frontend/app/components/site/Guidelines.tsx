import { AlertTriangle, Check, Timer, X } from "lucide-react";
import Reveal from "./Reveal";
import { UPLOAD_RULES } from "../../lib/rules";

const DO = [
  "MP4, 25–30 fps, up to 1080p",
  "Plain white / solid backdrop",
  "Lapel or external mic",
  "Face centred, well lit",
  "One speaker, one take",
  "Enough footage for the full script",
];

const DONT = [
  "Background music or chatter",
  "Multiple people on screen",
  "Heavy filters or beauty effects",
  "Walking, panning or jump cuts",
  "Hands or mic covering the mouth",
  "Long silences and repeated movements",
];

export default function Guidelines() {
  return (
    <section id="guidelines" className="bg-ink-900 py-16 sm:py-24 lg:py-32">
      <div className="mx-auto max-w-7xl px-6 sm:px-10 lg:px-16">
        <Reveal>
          <div className="flex items-center gap-3">
            <span className="h-px w-10 bg-accent" />
            <span className="font-inter text-[11px] uppercase tracking-[0.3em] text-accent-bright">
              Recording rules
            </span>
          </div>
        </Reveal>

        <Reveal delay={80}>
          <h2 className="mt-6 max-w-3xl font-podium text-[clamp(2rem,5vw,4rem)] uppercase leading-[0.95] tracking-tight text-white">
            Your output is only as good as your upload.
          </h2>
        </Reveal>

        <Reveal delay={140}>
          <p className="mt-6 max-w-2xl font-inter text-base leading-relaxed text-ink-400">
            Every complaint about AI avatars looking uncanny traces back to the
            source footage. Follow these rules once, get a persona you can reuse
            for a year. Ignore them and no amount of processing will save the
            result.
          </p>
        </Reveal>

        <Reveal delay={80}>
          <div className="mt-10 flex items-start gap-4 rounded-2xl border border-amber/30 bg-amber/5 p-6">
            <Timer className="mt-0.5 h-5 w-5 shrink-0 text-amber" />
            <p className="font-inter text-sm leading-relaxed text-ink-200">
              <span className="font-semibold text-amber">
                For an English presenter,
              </span>{" "}
              record the speaker in their natural accent. Include a short pause
              between ideas and keep the whole mouth visible.
            </p>
          </div>
        </Reveal>

        <div className="mt-14 grid gap-px overflow-hidden rounded-2xl border border-ink-800 bg-ink-800 sm:grid-cols-2">
          {UPLOAD_RULES.map((rule, i) => (
            <Reveal key={rule.title} delay={(i % 2) * 80} className="bg-ink-900">
              <div className="group h-full p-8">
                <div className="flex items-baseline gap-3">
                  <span className="font-podium text-sm text-accent transition-colors duration-300 group-hover:text-accent-bright">
                    {String(i + 1).padStart(2, "0")}
                  </span>
                  <h3 className="font-inter text-base font-semibold text-white transition-colors duration-300 group-hover:text-accent-bright">
                    {rule.title}
                  </h3>
                </div>
                <p className="mt-3 pl-8 font-inter text-sm leading-relaxed text-ink-400">
                  {rule.body}
                </p>
              </div>
            </Reveal>
          ))}
        </div>

        <div className="mt-10 grid gap-6 sm:grid-cols-2">
          <Reveal>
            <div className="hover-lift h-full rounded-2xl border border-mint/25 bg-mint/[0.04] p-8">
              <div className="flex items-center gap-2 font-inter text-[11px] uppercase tracking-[0.25em] text-mint">
                <Check className="h-4 w-4" /> Do this
              </div>
              <ul className="mt-6 space-y-3">
                {DO.map((item) => (
                  <li
                    key={item}
                    className="flex items-center gap-3 font-inter text-sm text-ink-200"
                  >
                    <Check className="h-4 w-4 shrink-0 text-mint" />
                    {item}
                  </li>
                ))}
              </ul>
            </div>
          </Reveal>

          <Reveal delay={100}>
            <div className="hover-lift h-full rounded-2xl border border-ink-700 bg-ink-850/60 p-8">
              <div className="flex items-center gap-2 font-inter text-[11px] uppercase tracking-[0.25em] text-ink-400">
                <AlertTriangle className="h-4 w-4" /> Avoid this
              </div>
              <ul className="mt-6 space-y-3">
                {DONT.map((item) => (
                  <li
                    key={item}
                    className="flex items-center gap-3 font-inter text-sm text-ink-300"
                  >
                    <X className="h-4 w-4 shrink-0 text-ink-500" />
                    {item}
                  </li>
                ))}
              </ul>
            </div>
          </Reveal>
        </div>

        <Reveal delay={60}>
          <p className="mt-10 max-w-3xl font-inter text-xs leading-relaxed text-ink-500">
            Consent notice — upload only footage of yourself, or footage you have
            explicit written permission to clone. Persona AI is built for people
            replicating their own likeness. Creating avatars of other people
            without their consent is a violation of the terms of use and the
            account will be terminated.
          </p>
        </Reveal>
      </div>
    </section>
  );
}
