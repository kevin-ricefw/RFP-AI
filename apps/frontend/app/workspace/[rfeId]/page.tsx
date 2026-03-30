import { Header } from "@/components/header";
import { SectionTree } from "@/components/section-tree";
import { Sidebar } from "@/components/sidebar";
import { WorkspaceShell } from "@/components/workspace-shell";
import { fetchSections } from "@/lib/api-client";

export default async function RfeWorkspacePage({ params }: { params: { rfeId: string } }) {
  const sections = await fetchSections(params.rfeId);

  return (
    <main className="min-h-screen">
      <Header />
      <div className="mx-auto flex max-w-7xl flex-col gap-4 px-6 py-6 lg:flex-row">
        <Sidebar />
        <div className="flex-1 space-y-4">
          <SectionTree rfeId={params.rfeId} sections={sections} />
          <WorkspaceShell rfeId={params.rfeId} />
        </div>
      </div>
    </main>
  );
}
