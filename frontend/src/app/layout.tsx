import type { Metadata } from "next";
import { Kalam } from "next/font/google";
import AppNav from "@/components/AppNav";
import ApiKeyGate from "@/components/ApiKeyGate";
import { AuthProvider } from "@/components/AuthProvider";
import "./globals.css";

// Handwritten/marker display font for the Maths Notes Creator's headings —
// self-hosted at build time by next/font (no runtime third-party request).
// Body text intentionally stays in the default sans font throughout for
// legibility ("illegible handwriting" is explicitly something to avoid).
const kalam = Kalam({
  subsets: ["latin"],
  weight: ["400", "700"],
  variable: "--font-hand",
  display: "swap",
});

export const metadata: Metadata = {
  title: "AI Maths Tutor",
  description: "An AI tutor and study-notes creator for IB Maths, GCSE, A-Level and more.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={kalam.variable}>
      <body className="min-h-screen text-slate-900 antialiased">
        <AuthProvider>
          <ApiKeyGate>
            <AppNav />
            {children}
          </ApiKeyGate>
        </AuthProvider>
      </body>
    </html>
  );
}
