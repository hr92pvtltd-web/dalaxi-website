"use client";

import { motion } from "framer-motion";

const partners = [
  "Microsoft Azure",
  "AWS",
  "Google Cloud",
  "Salesforce",
  "SAP",
  "Oracle",
  "OpenAI",
  "Snowflake",
];

export default function TechPartners() {
  return (
    <section className="relative z-10 py-20 px-6">
      <div className="max-w-[1300px] mx-auto">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="text-center mb-12"
        >
          <span className="text-purple-light text-sm font-semibold tracking-[0.2em] uppercase">
            // Tech Partners
          </span>
          <h2 className="text-3xl md:text-4xl font-bold text-white mt-4 mb-3">
            Built on World-Class Technology
          </h2>
          <p className="text-white/55 text-base max-w-lg mx-auto">
            We partner with global technology leaders to deliver enterprise
            solutions
          </p>
        </motion.div>

        <motion.div
          initial={{ opacity: 0 }}
          whileInView={{ opacity: 1 }}
          viewport={{ once: true }}
          transition={{ duration: 0.8, delay: 0.2 }}
          className="flex flex-wrap items-center justify-center gap-4"
        >
          {partners.map((p) => (
            <span
              key={p}
              className="glass-card px-5 py-3 text-white/50 font-semibold text-sm hover:text-white/70 hover:border-purple-glow/30 transition-all duration-300 cursor-default"
            >
              {p}
            </span>
          ))}
        </motion.div>
      </div>

      <div className="glow-line max-w-[1200px] mx-auto mt-16" />
    </section>
  );
}
