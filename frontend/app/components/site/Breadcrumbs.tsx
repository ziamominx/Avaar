import Link from "next/link";
import { ChevronRight } from "lucide-react";

export interface Crumb {
  label: string;
  href?: string;
}

export default function Breadcrumbs({ items }: { items: Crumb[] }) {
  return (
    <nav aria-label="Breadcrumb" className="flex flex-wrap items-center gap-2">
      {items.map((item, i) => {
        const last = i === items.length - 1;
        return (
          <span key={item.label} className="flex items-center gap-2">
            {item.href && !last ? (
              <Link
                href={item.href}
                className="font-inter text-xs uppercase tracking-widest text-ink-500 transition-colors hover:text-white"
              >
                {item.label}
              </Link>
            ) : (
              <span
                aria-current={last ? "page" : undefined}
                className="font-inter text-xs uppercase tracking-widest text-ink-300"
              >
                {item.label}
              </span>
            )}
            {!last && <ChevronRight className="h-3 w-3 text-ink-600" />}
          </span>
        );
      })}
    </nav>
  );
}
