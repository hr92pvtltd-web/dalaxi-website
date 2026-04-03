"use client";

import { motion } from "framer-motion";

export default function CTA() {
  return (
    <section
      id="cta"
      className="relative z-10 py-32 px-6 overflow-hidden"
    >
      {/* Big cosmic glow */}
      <div className="nebula nebula-purple w-[700px] h-[700px] left-1/2 -translate-x-1/2 top-1/2 -translate-y-1/2 absolute" />
      <div className="nebula nebula-blue w-[400px] h-[400px] left-1/2 -translate-x-1/2 top-1/2 -translate-y-1/2 absolute" />

      {/* Orbital rings */}
      <div className="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2 pointer-events-none">
        <div className="animate-orbit-slow w-[600px] h-[300px] border border-purple-glow/8 rounded-[50%] absolute -translate-x-1/2 -translate-y-1/2 rotate-[-10deg]" />
        <div className="animate-orbit-reverse w-[750px] h-[380px] border border-purple-glow/5 rounded-[50%] absolute -translate-x-1/2 -translate-y-1/2 rotate-[15deg]" />
      </div>

      <motion.div
        initial={{ opacity: 0, y: 30 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true }}
        transition={{ duration: 0.7 }}
        className="relative z-10 max-w-3xl mx-auto text-center"
      >
        <h2 className="text-4xl md:text-6xl font-bold text-white mb-4">
          Ready to Build the
        </h2>
        <h2 className="text-4xl md:text-6xl font-bold gradient-text-purple mb-8">
          Future?
        </h2>
        <p className="text-white/60 text-lg md:text-xl leading-relaxed mb-12 max-w-2xl mx-auto">
          Let&apos;s discuss how Dalaxi can architect the intelligent systems
          your enterprise needs to lead in the AI era.
        </p>

        <div className="flex flex-col sm:flex-row items-center justify-center gap-4">
          <a
            href="#"
            className="px-8 py-4 rounded-full bg-blue-electric text-white font-semibold text-base btn-glow"
          >
            Get Free Assessment
          </a>
          <a
            href="#"
            className="px-8 py-4 rounded-full border border-white/20 text-white font-semibold text-base hover:border-white/40 hover:bg-white/5 transition-all duration-300"
          >
            Schedule a Call →
          </a>
        </div>
      </motion.div>
    </section>
  );
}
