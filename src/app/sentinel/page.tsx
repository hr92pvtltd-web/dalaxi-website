import type { Metadata } from "next";
import CosmicBackground from "@/components/CosmicBackground";
import Navbar from "@/components/Navbar";
import Footer from "@/components/Footer";
import UploadForm from "./UploadForm";

export const metadata: Metadata = {
  title: "Clause Sentinel — Red-flag scan for SAFEs, MSAs, and leases",
  description:
    "Drop a contract PDF, get a plain-English red-flag report in under 90 seconds. Built for SMB founders signing SAFEs, vendor agreements, and commercial leases without a lawyer in the room.",
};

export default function ClauseSentinelPage() {
  return (
    <>
      <CosmicBackground />
      <Navbar />
      <main className="relative z-10 min-h-screen pt-32 pb-24 px-4">
        <div className="max-w-3xl mx-auto">
          <header className="text-center mb-12 space-y-4">
            <p className="text-xs uppercase tracking-[0.3em] text-purple-light/80">
              Clause Sentinel
            </p>
            <h1 className="text-4xl sm:text-5xl font-bold leading-tight">
              Find the clauses that bite{" "}
              <span className="bg-gradient-to-r from-purple-light to-blue-light bg-clip-text text-transparent">
                before you sign
              </span>
              .
            </h1>
            <p className="text-base sm:text-lg text-white/60 max-w-2xl mx-auto">
              Upload a SAFE, MSA, vendor agreement, or commercial lease. Get a plain-English red-flag report in under 90 seconds. Built for founders and operators who can&rsquo;t put a lawyer on every contract.
            </p>
          </header>

          <UploadForm />

          <section className="mt-20 grid sm:grid-cols-3 gap-4 text-sm">
            <Feature
              title="Severity-ranked"
              body="Each finding is tagged Critical / High / Medium / Low so you know what to escalate."
            />
            <Feature
              title="Plain English"
              body="No 'WHEREAS', no 'shall'. Just what the clause means and what to ask for."
            />
            <Feature
              title="Suggested redlines"
              body="Each finding ships with a one-sentence ask you can paste into your reply."
            />
          </section>
        </div>
      </main>
      <Footer />
    </>
  );
}

function Feature({ title, body }: { title: string; body: string }) {
  return (
    <div className="glass-card p-5">
      <h3 className="font-semibold mb-1">{title}</h3>
      <p className="text-white/55">{body}</p>
    </div>
  );
}
