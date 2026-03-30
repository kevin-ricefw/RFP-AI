import Link from "next/link";

import { Header } from "@/components/header";

export default function HomePage() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-100 via-slate-100 to-brand-50">
      <Header />
      <section className="mx-auto max-w-5xl px-6 py-16">
        <div className="panel p-8">
          <p className="text-sm uppercase tracking-[0.18em] text-brand-700">Production Skeleton</p>
          <h2 className="mt-2 text-3xl font-semibold text-slate-900">RFE Section Assistant</h2>
          <p className="mt-4 max-w-2xl text-slate-600">
            Upload RFEs, parse sections, ask section-aware questions, draft responses, and inspect evidence.
            This scaffold is wired with mock data and API stubs ready for real AI engine integration.
          </p>
          <div className="mt-8 flex gap-3">
            <Link
              href="/workspace"
              className="rounded-lg bg-brand-700 px-4 py-2 font-medium text-white hover:bg-brand-900"
            >
              Open Workspace
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
}
