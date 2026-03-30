import "./globals.css";
import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "RFE Section Assistant",
  description: "Skeleton workspace for section-wise RFE response drafting"
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
