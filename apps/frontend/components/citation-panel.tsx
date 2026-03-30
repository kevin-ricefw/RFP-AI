import { Citation } from "@/lib/types";

export function CitationPanel({ citations }: { citations: Citation[] }) {
  return (
    <div className="panel">
      <h3 className="text-lg font-semibold">Citations</h3>
      <ul className="mt-3 space-y-2">
        {citations.map((citation) => (
          <li key={citation.citation_id} className="rounded-lg border border-slate-200 p-3 text-sm">
            <p className="font-medium">{citation.source_label}</p>
            <p className="mt-1 text-slate-600">{citation.excerpt}</p>
            <p className="mt-1 text-xs text-slate-500">{citation.locator}</p>
          </li>
        ))}
      </ul>
    </div>
  );
}
