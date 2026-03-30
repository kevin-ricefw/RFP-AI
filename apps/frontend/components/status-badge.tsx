export function StatusBadge({ status }: { status: string }) {
  const color = status === "ready" ? "bg-emerald-100 text-emerald-700" : "bg-amber-100 text-amber-700";

  return <span className={`rounded-full px-2 py-1 text-xs font-medium ${color}`}>{status}</span>;
}
