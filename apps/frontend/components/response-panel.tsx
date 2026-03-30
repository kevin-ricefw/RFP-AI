export function ResponsePanel({ answer }: { answer: string }) {
  return (
    <div className="panel">
      <h3 className="text-lg font-semibold">Response Panel</h3>
      <p className="mt-3 whitespace-pre-line text-sm text-slate-700">{answer}</p>
    </div>
  );
}
