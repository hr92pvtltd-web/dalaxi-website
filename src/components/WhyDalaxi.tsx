"use client";

import { motion } from "framer-motion";

const differentiators = [
  {
    num: "01",
    title: "Industry-Specific Expertise",
    desc: "Deep domain knowledge in BFSI, healthcare, retail, manufacturing, and telecom.",
  },
  {
    num: "02",
    title: "AI-First Architecture",
    desc: "Every solution leverages machine learning for smarter automation and predictive insights.",
  },
  {
    num: "03",
    title: "End-to-End Delivery",
    desc: "Strategy to deployment to managed services \u2014 one partner for complete transformation.",
  },
  {
    num: "04",
    title: "Enterprise-Grade Security",
    desc: "SOC 2 compliant, zero-trust architecture, full data sovereignty and governance.",
  },
];

const metrics = [
  { value: "99.9%", label: "Uptime SLA Guarantee", accent: true },
  { value: "40%", label: "Avg Cost Reduction", accent: false },
  { value: "3\u00d7", label: "Faster Time-to-Market", accent: true },
  { value: "24/7", label: "Dedicated Support & SRE", accent: false },
];

export default function WhyDalaxi() {
  return (
    <section id="why-dalaxi" className="relative z-10 py-24 px-6">
      {/* Ambient */}
      <div className="nebula nebula-purple w-[500px] h-[500px] -right-60 top-0 absolute" />
      <div className="nebula nebula-blue w-[300px] h-[300px] -right-20 bottom-20 absolute" />

      {/* Orbital decoration */}
      <div className="absolute right-[15%] top-1/2 -translate-y-1/2 pointer-events-none hidden xl:block">
        <div className="animate-orbit-slow w-[400px] h-[200px] border border-purple-glow/8 rounded-[50%] absolute -translate-x-1/2 -translate-y-1/2 rotate-[-15deg]" />
        <div className="animate-orbit-reverse w-[500px] h-[250px] border border-purple-glow/5 rounded-[50%] absolute -translate-x-1/2 -translate-y-1/2 rotate-[10deg]" />
      </div>

      <div className="max-w-[1300px] mx-auto grid grid-cols-1 lg:grid-cols-2 gap-16 items-start">
        {/* Left Column */}
        <motion.div
          initial={{ opacity: 0, x: -30 }}
          whileInView={{ opacity: 1, x: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6 }}
        >
          <span className="text-purple-light text-sm font-semibold tracking-[0.2em] uppercase">
            // Why Dalaxi
          </span>
          <h2 className="text-4xl md:text-5xl font-bold text-white mt-4 mb-2">
            The Enterprise
          </h2>
          <h2 className="text-4xl md:text-5xl font-bold gradient-text-purple mb-6">
            Edge.
          </h2>
          <p className="text-white/60 text-lg leading-relaxed mb-12 max-w-lg">
            We don&apos;t just build software — we architect competitive
            advantage through intelligent systems designed for your industry.
          </p>

          {/* Differentiators */}
          <div className="space-y-8">
            {differentiators.map((d, idx) => (
              <motion.div
                key={d.num}
                initial={{ opacity: 0, x: -20 }}
                whileInView={{ opacity: 1, x: 0 }}
                viewport={{ once: true }}
                transition={{ duration: 0.4, delay: idx * 0.1 }}
                className="flex gap-4"
              >
                <div className="flex items-center gap-2 shrink-0">
                  <span className="text-purple-light font-bold text-xl">
                    {d.num}
                  </span>
                  <span className="w-2 h-2 rounded-full bg-purple-light/60" />
                </div>
                <div>
                  <h3 className="text-white font-bold text-lg mb-1">
                    {d.title}
                  </h3>
                  <p className="text-white/45 text-sm leading-relaxed">
                    {d.desc}
                  </p>
                </div>
              </motion.div>
            ))}
          </div>
        </motion.div>

        {/* Right Column — Glass metrics card */}
        <motion.div
          initial={{ opacity: 0, x: 30 }}
          whileInView={{ opacity: 1, x: 0 }}
          viewport={{ once: true }}
          transition={{ duration: 0.6, delay: 0.2 }}
          className="glass-card-strong p-10 lg:mt-16"
        >
          <p className="text-white/35 text-xs tracking-[0.2em] uppercase mb-8">
            Performance Metrics
          </p>
          <div className="space-y-0">
            {metrics.map((m, idx) => (
              <div key={m.label}>
                <div className="py-6">
                  <div
                    className={`text-4xl md:text-5xl font-bold mb-2 ${
                      m.accent ? "text-purple-light" : "text-blue-light"
                    }`}
                  >
                    {m.value}
                  </div>
                  <div className="text-white/40 text-sm">{m.label}</div>
                </div>
                {idx < metrics.length - 1 && (
                  <div className="h-px bg-white/6" />
                )}
              </div>
            ))}
          </div>
        </motion.div>
      </div>

      {/* Glow divider */}
      <div className="glow-line max-w-[1200px] mx-auto mt-24" />
    </section>
  );
}
