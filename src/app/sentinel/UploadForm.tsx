"use client";

import { useState, useRef } from "react";
import type { SentinelReport, SeverityLevel } from "@/lib/sentinel/rules";

type AnalyzeResponse = {
  report: SentinelReport;
  usage: {
    input_tokens: number;
    output_tokens: number;
    cache_read_input_tokens: number;
    cache_creation_input_tokens: number;
  };
};

const SEVERITY_STYLE: Record<SeverityLevel, { dot: string; chip: string; label: string }> = {
  critical: {
    dot: "bg-red-500",
    chip: "bg-red-500/15 text-red-200 border-red-500/40",
    label: "Critical",
  },
  high: {
    dot: "bg-orange-400",
    chip: "bg-orange-500/15 text-orange-200 border-orange-500/40",
    label: "High",
  },
  medium: {
    dot: "bg-yellow-400",
    chip: "bg-yellow-500/15 text-yellow-200 border-yellow-500/40",
    label: "Medium",
  },
  low: {
    dot: "bg-blue-400",
    chip: "bg-blue-500/15 text-blue-200 border-blue-500/40",
    label: "Low",
  },
};

export default function UploadForm() {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [data, setData] = useState<AnalyzeResponse | null>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!file) return;
    setLoading(true);
    setError(null);
    setData(null);

    const fd = new FormData();
    fd.append("file", file);

    try {
      const res = await fetch("/api/sentinel/analyze", {
        method: "POST",
        body: fd,
      });
      const json = await res.json();
      if (!res.ok) {
        setError(json.error ?? `Request failed (${res.status})`);
      } else {
        setData(json);
      }
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setLoading(false);
    }
  }

  function reset() {
    setFile(null);
    setData(null);
    setError(null);
    if (inputRef.current) inputRef.current.value = "";
  }

  if (data) {
    return (
      <div className="space-y-8">
        <div className="flex items-center justify-between gap-4 flex-wrap">
          <div>
            <p className="text-sm text-white/50">Report for</p>
            <p className="text-lg font-medium">{file?.name}</p>
          </div>
          <button
            onClick={reset}
            className="px-4 py-2 rounded-lg border border-white/15 hover:border-white/30 text-sm transition"
          >
            Scan another
          </button>
        </div>
        <Report data={data} />
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-6">
      <label className="block">
        <div className="glass-card p-8 text-center hover:border-purple-light/60 transition cursor-pointer">
          <input
            ref={inputRef}
            type="file"
            accept="application/pdf,.pdf"
            onChange={(e) => setFile(e.target.files?.[0] ?? null)}
            className="hidden"
          />
          {file ? (
            <div>
              <p className="font-medium">{file.name}</p>
              <p className="text-sm text-white/50 mt-1">
                {(file.size / 1024 / 1024).toFixed(2)} MB · click to choose a different file
              </p>
            </div>
          ) : (
            <div>
              <p className="text-lg font-medium">Drop a contract PDF</p>
              <p className="text-sm text-white/50 mt-2">
                SAFE · MSA · NDA · Lease · Vendor agreement · up to 10MB
              </p>
            </div>
          )}
        </div>
      </label>

      {error && (
        <div className="rounded-lg border border-red-500/40 bg-red-500/10 p-4 text-sm text-red-200">
          {error}
        </div>
      )}

      <button
        type="submit"
        disabled={!file || loading}
        className="w-full py-4 rounded-xl bg-gradient-to-r from-[var(--purple-mid)] to-[var(--blue-electric)] text-white font-semibold disabled:opacity-40 disabled:cursor-not-allowed hover:brightness-110 transition"
      >
        {loading ? "Scanning… (this takes 30–90s)" : "Scan for red flags"}
      </button>

      <p className="text-xs text-white/40 text-center">
        Clause Sentinel is not legal advice. It is a careful first-pass reader to help you decide what to escalate to a lawyer.
      </p>
    </form>
  );
}

function Report({ data }: { data: AnalyzeResponse }) {
  const { report } = data;
  const severityCounts = report.findings.reduce<Record<SeverityLevel, number>>(
    (acc, f) => {
      acc[f.severity] = (acc[f.severity] ?? 0) + 1;
      return acc;
    },
    { critical: 0, high: 0, medium: 0, low: 0 },
  );

  return (
    <div className="space-y-6">
      <div className="glass-card-strong p-6 space-y-4">
        <div className="flex items-center gap-2 text-xs text-white/50 uppercase tracking-widest">
          <span>{report.document_type}</span>
          <span className="text-white/30">·</span>
          <span>{report.findings.length} findings</span>
        </div>
        <p className="text-base leading-relaxed">{report.summary}</p>

        <div className="flex gap-2 flex-wrap pt-2">
          {(Object.keys(severityCounts) as SeverityLevel[]).map((sev) =>
            severityCounts[sev] > 0 ? (
              <span
                key={sev}
                className={`px-3 py-1 rounded-full text-xs border ${SEVERITY_STYLE[sev].chip}`}
              >
                {severityCounts[sev]} {SEVERITY_STYLE[sev].label}
              </span>
            ) : null,
          )}
        </div>
      </div>

      <div className="glass-card p-6">
        <h3 className="text-sm font-semibold text-white/80 mb-4 uppercase tracking-widest">
          Key terms
        </h3>
        <dl className="grid sm:grid-cols-2 gap-x-6 gap-y-3 text-sm">
          <div>
            <dt className="text-white/40">Parties</dt>
            <dd>{report.key_terms.parties.join(", ") || "—"}</dd>
          </div>
          <div>
            <dt className="text-white/40">Term</dt>
            <dd>{report.key_terms.term}</dd>
          </div>
          <div>
            <dt className="text-white/40">Total value</dt>
            <dd>{report.key_terms.total_value}</dd>
          </div>
          <div>
            <dt className="text-white/40">Governing law</dt>
            <dd>{report.key_terms.governing_law}</dd>
          </div>
        </dl>
      </div>

      <div className="space-y-4">
        {report.findings.map((f, i) => (
          <article
            key={i}
            className="glass-card p-6 space-y-3 hover:border-purple-light/40 transition"
          >
            <div className="flex items-start gap-3">
              <span
                className={`mt-2 w-2.5 h-2.5 rounded-full ${SEVERITY_STYLE[f.severity].dot} shrink-0`}
                aria-hidden
              />
              <div className="flex-1 min-w-0">
                <div className="flex items-center gap-2 flex-wrap">
                  <h4 className="font-semibold">{f.title}</h4>
                  <span
                    className={`px-2 py-0.5 rounded-full text-[11px] border ${SEVERITY_STYLE[f.severity].chip}`}
                  >
                    {SEVERITY_STYLE[f.severity].label}
                  </span>
                  <span className="text-[11px] text-white/40">{f.category}</span>
                </div>
              </div>
            </div>

            <blockquote className="border-l-2 border-purple-light/40 pl-3 text-sm text-white/60 italic">
              &ldquo;{f.quote}&rdquo;
            </blockquote>

            <div className="space-y-2 text-sm">
              <p>
                <span className="text-white/40">In plain English: </span>
                {f.plain_english}
              </p>
              <p>
                <span className="text-white/40">Why it matters: </span>
                {f.why_it_matters}
              </p>
              <p>
                <span className="text-white/40">Suggested redline: </span>
                <span className="text-white/90">{f.suggested_redline}</span>
              </p>
            </div>
          </article>
        ))}
      </div>

      {report.findings.length === 0 && (
        <div className="glass-card p-6 text-center text-white/60">
          No findings flagged. Either the document is unusually clean, or it is not a contract Clause Sentinel knows how to grade.
        </div>
      )}

      <p className="text-xs text-white/40 text-center pt-4">
        Tokens: {data.usage.input_tokens} in · {data.usage.output_tokens} out · {data.usage.cache_read_input_tokens} cached
      </p>
    </div>
  );
}
