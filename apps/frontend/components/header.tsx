export function Header() {
  return (
    <header className="border-b border-slate-200 bg-white">
      <div className="mx-auto flex max-w-7xl items-center justify-between px-6 py-4">
        <div>
          <p className="text-xs uppercase tracking-[0.18em] text-brand-700">RFE Workspace</p>
          <h1 className="text-xl font-semibold text-slate-900">RFE Section Assistant</h1>
        </div>
        <div className="rounded-lg bg-brand-50 px-3 py-1 text-sm text-brand-700">Skeleton Mode</div>
      </div>
    </header>
  );
}
