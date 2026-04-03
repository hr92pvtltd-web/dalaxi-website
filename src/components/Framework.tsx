"use client";

import { motion } from "framer-motion";

const phases = [
  {
    num: 1,
    title: "DISCOVER",
    desc: "Deep-dive analysis of your business processes, pain points, and technology landscape",
  },
  {
    num: 2,
    title: "ARCHITECT",
    desc: "Solution design with security-first principles and scalable integration strategy",
  },
  {
    num: 3,
    title: "ENGINEER",
    desc: "Agile development with CI/CD pipelines, automated testing, and quality gates",
  },
  {
    num: 4,
    title: "EVOLVE",
    desc: "AI-driven monitoring, continuous optimization, and managed services partnership",
  },
];

export default function Framework() {
  return (
    <section id="framework" className="relative z-10 py-24 px-6">
      <div className="nebula nebula-purple w-[600px] h-[600px] left-1/2 -translate-x-1/2 top-1/2 -translate-y-1/2 absolute" />

      <div className="max-w-[1300px] mx-auto">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="text-center mb-16"
        >
          <span className="text-purple-light text-sm font-semibold tracking-[0.2em] uppercase">
            // Our Framework
          </span>
          <h2 className="text-4xl md:text-5xl font-bold text-white mt-4 mb-4">
            The Dalaxi Method&trade;
          </h2>
          <p className="text-white/60 text-lg max-w-xl mx-auto">
            A proven 4-phase methodology that ensures predictable, scalable
            outcomes
          </p>
        </motion.div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 relative">
          {phases.map((phase, idx) => (
            <motion.div
              key={phase.title}
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: idx * 0.12 }}
              className="glass-card card-hover p-8 text-center relative"
            >
              {/* Phase number */}
              <div className="w-[72px] h-[72px] mx-auto mb-6 rounded-full bg-purple-deep/30 border border-purple-glow/30 flex items-center justify-center">
                <span className="text-white font-bold text-2xl">
                  {phase.num}
                </span>
              </div>

              {/* Title */}
              <h3 className="text-purple-light font-bold text-lg mb-4 tracking-wide">
                {phase.title}
              </h3>

              {/* Description */}
              <p className="text-white/55 text-sm leading-relaxed">
                {phase.desc}
              </p>

              {/* Connection arrow (not on last) */}
              {idx < phases.length - 1 && (
                <div className="hidden lg:flex absolute -right-3 top-1/2 -translate-y-1/2 z-20 text-purple-light/35 text-2xl">
                  →
                </div>
              )}
            </motion.div>
          ))}
        </div>
      </div>

      <div className="glow-line max-w-[1200px] mx-auto mt-24" />
    </section>
  );
}
