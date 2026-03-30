import { Header } from "@/components/header";
import { Sidebar } from "@/components/sidebar";
import { WorkspaceShell } from "@/components/workspace-shell";

export default function SectionDetailPage({
  params
}: {
  params: { rfeId: string; sectionId: string };
}) {
  return (
    <main className="min-h-screen">
      <Header />
      <div className="mx-auto flex max-w-7xl flex-col gap-4 px-6 py-6 lg:flex-row">
        <Sidebar />
        <div className="flex-1 space-y-4">
          <div className="panel">
            <h2 className="text-xl font-semibold">Section Detail</h2>
            <p className="mt-2 text-sm text-slate-600">
              RFE: {params.rfeId} | Section: {params.sectionId}
            </p>
            <p className="mt-3 text-sm text-slate-700">
              Placeholder section content. TODO: fetch GET /api/v1/rfe/{params.rfeId}/sections/
              {params.sectionId} for live text.
            </p>
          </div>
          <WorkspaceShell rfeId={params.rfeId} />
        </div>
      </div>
    </main>
  );
}
