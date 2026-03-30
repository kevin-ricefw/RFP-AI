import Link from "next/link";

import { Header } from "@/components/header";
import { Sidebar } from "@/components/sidebar";
import { UploadCard } from "@/components/upload-card";
import { MOCK_RFE_ID } from "@/lib/mock-data";

export default function WorkspacePage() {
  return (
    <main className="min-h-screen">
      <Header />
      <div className="mx-auto flex max-w-7xl flex-col gap-4 px-6 py-6 lg:flex-row">
        <Sidebar />
        <div className="flex-1 space-y-4">
          <UploadCard />
          <div className="panel">
            <h2 className="text-lg font-semibold">Recent RFEs</h2>
            <p className="mt-2 text-sm text-slate-600">Using mock records for now.</p>
            <Link href={`/workspace/${MOCK_RFE_ID}`} className="mt-3 inline-block text-brand-700 hover:underline">
              Open RFE: {MOCK_RFE_ID}
            </Link>
          </div>
        </div>
      </div>
    </main>
  );
}
