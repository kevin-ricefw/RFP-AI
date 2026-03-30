import Link from "next/link";

import { StatusBadge } from "@/components/status-badge";
import { SectionMetadata } from "@/lib/types";

export function SectionTree({ rfeId, sections }: { rfeId: string; sections: SectionMetadata[] }) {
  return (
    <div className="panel">
      <h2 className="text-lg font-semibold">Sections</h2>
      <ul className="mt-3 space-y-2">
        {sections.map((section) => (
          <li key={section.section_id} className="rounded-lg border border-slate-200 p-3">
            <div className="flex items-center justify-between gap-2">
              <Link
                href={`/workspace/${rfeId}/section/${section.section_id}`}
                className="font-medium text-brand-700 hover:underline"
              >
                {section.section_key} {section.title}
              </Link>
              <StatusBadge status={section.status} />
            </div>
          </li>
        ))}
      </ul>
    </div>
  );
}
