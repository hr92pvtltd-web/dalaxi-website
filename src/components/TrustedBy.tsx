"use client";

import { motion } from "framer-motion";

const logos = [
  "Microsoft",
  "AWS",
  "Google Cloud",
  "Unilever",
  "HBL",
  "Jazz",
  "Engro",
  "Nestl\u00e9",
];

export default function TrustedBy() {
  return (
    <section className="relative z-10 py-12 px-6">
      <motion.div
        initial={{ opacity: 0 }}
        whileInView={{ opacity: 1 }}
        viewport={{ once: true }}
        transition={{ duration: 0.8 }}
        className="max-w-[1300px] mx-auto text-center"
      >
        <p className="text-white/35 text-xs tracking-[0.25em] uppercase mb-8">
          Trusted by Industry Leaders
        </p>
        <div className="flex flex-wrap items-center justify-center gap-8 md:gap-14">
          {logos.map((name) => (
            <span
              key={name}
              className="text-white/20 font-bold text-base md:text-lg hover:text-white/40 transition-colors duration-300"
            >
              {name}
            </span>
          ))}
        </div>
      </motion.div>

      {/* Glow divider */}
      <div className="glow-line max-w-[1200px] mx-auto mt-12" />
    </section>
  );
}
