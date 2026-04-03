"use client";

import { motion } from "framer-motion";

const caseMetrics = [
  { value: "60%", label: "Cost Reduction" },
  { value: "3\u00d7", label: "Processing Speed" },
  { value: "$50M+", label: "Annual Revenue Impact" },
  { value: "99.99%", label: "System Uptime" },
];

export default function CaseStudy() {
  return (
    <section id="case-study" className="relative z-10 py-24 px-6">
      <div className="nebula nebula-blue w-[400px] h-[400px] -left-40 top-10 absolute" />
      <div className="nebula nebula-purple w-[350px] h-[350px] -right-40 bottom-10 absolute" />

      <div className="max-w-[1200px] mx-auto">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="text-center mb-12"
        >
          <span className="text-purple-light text-sm font-semibold tracking-[0.2em] uppercase">
            // Case Study
          </span>
          <h2 className="text-4xl md:text-5xl font-bold text-white mt-4">
            Real Results. Real Impact.
          </h2>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, y: 30 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6, delay: 0.15 }}
          className="glass-card-strong p-10 md:p-14"
        >
          {/* Client badge */}
          <div className="text-center mb-10">
            <span className="inline-flex items-center px-5 py-2 rounded-full border border-purple-glow/30 bg-purple-deep/20 text-purple-light text-sm font-medium">
              Fortune 500 Financial Services Client
            </span>
          </div>

          {/* Metrics */}
          <div className="grid grid-cols-2 md:grid-cols-4 gap-8 mb-12">
            {caseMetrics.map((m) => (
              <div key={m.label} className="text-center">
                <div className="text-4xl md:text-5xl font-bold text-purple-light mb-2">
                  {m.value}
                </div>
                <div className="text-white/40 text-sm">{m.label}</div>
              </div>
            ))}
          </div>

          {/* Divider */}
          <div className="h-px bg-white/8 mb-10" />

          {/* Quote */}
          <blockquote className="text-center max-w-3xl mx-auto mb-6">
            <p className="text-white/75 text-lg md:text-xl italic leading-relaxed">
              &ldquo;Dalaxi became a strategic technology partner that
              fundamentally changed how we operate, compete, and serve our
              customers.&rdquo;
            </p>
          </blockquote>
          <p className="text-center text-white/35 text-sm">
            — Chief Technology Officer, Fortune 500 Enterprise Client
          </p>

          {/* Link */}
          <div className="text-center mt-8">
            <a
              href="#"
              className="text-purple-light font-semibold hover:text-white transition-colors"
            >
              View All Case Studies →
            </a>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
