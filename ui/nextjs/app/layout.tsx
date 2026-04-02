import './globals.css';
import type { ReactNode } from 'react';

export const metadata = {
  title: 'RFP Response Copilot',
  description: 'Next.js frontend for the RFP automation backend',
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
