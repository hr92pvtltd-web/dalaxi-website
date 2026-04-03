"use client";

import { motion } from "framer-motion";

const industries = [
  {
    icon: "♦",
    title: "Banking & Finance",
    desc: "Digital banking, fintech platforms, fraud detection, regulatory compliance",
  },
  {
    icon: "✚",
    title: "Healthcare & Life Sciences",
    desc: "EMR/EHR, telemedicine, clinical AI, HIPAA-compliant platforms",
  },
  {
    icon: "●",
    title: "Retail & E-Commerce",
    desc: "Omnichannel, AI-powered inventory, personalization engines, loyalty systems",
  },
  {
    icon: "⚒",
    title: "Manufacturing & Supply Chain",
    desc: "Smart factory, IIoT, predictive maintenance, supply chain AI",
  },
  {
    icon: "▲",
    title: "Telecom & Media",
    desc: "Network optimization, OTT platforms, subscriber analytics, 5G solutions",
  },
  {
    icon: "⚡",
    title: "Energy & Utilities",
    desc: "Smart grid management, renewable optimization, asset intelligence",
  },
];

export default function Industries() {
  return (
    <section id="industries" className="relative z-10 py-24 px-6">
      <div className="nebula nebula-purple w-[400px] h-[400px] left-1/2 -translate-x-1/2 top-0 absolute" />

      <div className="max-w-[1300px] mx-auto">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="text-center mb-16"
        >
          <span className="text-purple-light text-sm font-semibold tracking-[0.2em] uppercase">
            // Industries
          </span>
          <h2 className="text-4xl md:text-5xl font-bold text-white mt-4 mb-4">
            Sectors We Transform
          </h2>
          <p className="text-white/60 text-lg max-w-2xl mx-auto">
            Deep vertical expertise delivering measurable impact across
            regulated industries
          </p>
        </motion.div>

        <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
          {industries.map((ind, idx) => (
            <motion.div
              key={ind.title}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.4, delay: idx * 0.08 }}
              className="glass-card card-hover p-5 text-center group cursor-pointer"
            >
              {/* Icon */}
              <div className="w-14 h-14 mx-auto mb-4 rounded-full bg-purple-deep/25 border border-purple-glow/15 flex items-center justify-center group-hover:border-purple-glow/40 transition-colors">
                <span className="text-purple-light text-xl">{ind.icon}</span>
              </div>

              {/* Title */}
              <h3 className="text-white font-bold text-sm mb-3 leading-snug">
                {ind.title}
              </h3>

              {/* Desc */}
              <p className="text-white/40 text-xs leading-relaxed mb-4">
                {ind.desc}
              </p>

              {/* Link */}
              <span className="text-purple-light text-xs font-semibold opacity-0 group-hover:opacity-100 transition-opacity">
                Learn More →
              </span>
            </motion.div>
          ))}
        </div>
      </div>

      <div className="glow-line max-w-[1200px] mx-auto mt-24" />
    </section>
  );
}
