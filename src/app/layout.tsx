import type { Metadata } from "next";
import { Poppins } from "next/font/google";
import "./globals.css";

const poppins = Poppins({
  subsets: ["latin"],
  weight: ["300", "400", "500", "600", "700", "800"],
  variable: "--font-poppins",
});

export const metadata: Metadata = {
  title: "Dalaxi | AI-Powered Enterprise Solutions & Digital Transformation",
  description:
    "Dalaxi simplifies complexity by transforming data into intelligent, scalable solutions. Enterprise software development, AI automation, digital CX, and advanced technical SEO for global businesses.",
  keywords: [
    "AI solutions",
    "enterprise software",
    "digital transformation",
    "ERP systems",
    "AI automation",
    "programmatic advertising",
    "technical SEO",
    "UX/UI design",
    "custom software development",
    "Dalaxi",
  ],
  openGraph: {
    title: "Dalaxi | Simplifying Complexity. Scaling Intelligence.",
    description:
      "We architect enterprise-grade AI ecosystems that transform your data into intelligent, scalable solutions.",
    url: "https://dalaxi.com",
    siteName: "Dalaxi",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en" className={`${poppins.variable} h-full antialiased`}>
      <body className="min-h-full flex flex-col font-[var(--font-poppins)]">
        {children}
      </body>
    </html>
  );
}
