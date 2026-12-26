import type { Metadata } from "next";
import { Kalam } from "next/font/google";
import AccessGate from "@/components/AccessGate";
import AppNav from "@/components/AppNav";
import PaywallModal from "@/components/PaywallModal";
import TrialBanner from "@/components/TrialBanner";
import { AuthProvider } from "@/components/AuthProvider";
import "./globals.css";
import { Analytics } from "@vercel/analytics/next";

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
  title: { default: "EcoMaths by Miss Darine", template: "%s | EcoMaths by Miss Darine" },
  applicationName: "EcoMaths by Miss Darine",
  description: "EcoMaths by Miss Darine: step-by-step solutions, study notes and past-paper model answers for IB Maths, GCSE, A-Level and more.",
  openGraph: { siteName: "EcoMaths by Miss Darine", title: "EcoMaths by Miss Darine" },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className={kalam.variable}>
      <body className="min-h-screen text-slate-900 antialiased">
        <AuthProvider>
          <AccessGate>
            <AppNav />
            <TrialBanner />
            <PaywallModal />
            {children}
          </AccessGate>
        </AuthProvider>
        <Analytics />
      </body>
    </html>
  );
}
