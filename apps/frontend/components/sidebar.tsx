import Link from "next/link";

export function Sidebar() {
  return (
    <aside className="panel w-full lg:w-60">
      <nav className="space-y-2 text-sm">
        <Link href="/workspace" className="block rounded-md px-3 py-2 hover:bg-slate-100">
          Workspace Dashboard
        </Link>
        <Link href="/workspace/rfe_mock_001" className="block rounded-md px-3 py-2 hover:bg-slate-100">
          RFE Browser
        </Link>
      </nav>
    </aside>
  );
}
