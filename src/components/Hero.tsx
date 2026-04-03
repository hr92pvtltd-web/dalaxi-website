"use client";

import { motion } from "framer-motion";

export default function Hero() {
  return (
    <section className="relative min-h-screen flex flex-col items-center justify-center overflow-hidden pt-24 pb-16">
      {/* Cosmic background elements */}
      <div className="absolute inset-0 grid-overlay opacity-40" />

      {/* Nebula glows */}
      <div className="nebula nebula-purple w-[500px] h-[500px] -top-20 -right-40 absolute" />
      <div className="nebula nebula-blue w-[400px] h-[400px] bottom-20 -left-40 absolute" />
      <div className="nebula nebula-purple w-[300px] h-[300px] top-1/3 left-1/2 absolute" />

      {/* Orbital rings */}
      <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 pointer-events-none">
        <div className="animate-orbit-slow w-[600px] h-[300px] border border-purple-glow/10 rounded-[50%] absolute -translate-x-1/2 -translate-y-1/2 rotate-[-15deg]" />
        <div className="animate-orbit-reverse w-[750px] h-[380px] border border-blue-electric/8 rounded-[50%] absolute -translate-x-1/2 -translate-y-1/2 rotate-[10deg]" />
      </div>

      {/* Content */}
      <div className="relative z-10 max-w-5xl mx-auto px-6 text-center">
        {/* Badge */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
          className="inline-flex items-center gap-2 px-5 py-2 rounded-full border border-purple-glow/30 bg-purple-deep/20 backdrop-blur-sm mb-8"
        >
          <span className="text-purple-light text-sm font-medium">
            ✦ AI-Powered Enterprise Solutions ✦
          </span>
        </motion.div>

        {/* Headline */}
        <motion.h1
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7, delay: 0.15 }}
          className="text-5xl md:text-7xl font-extrabold leading-tight mb-4"
        >
          Simplifying Complexity.
        </motion.h1>

        <motion.h1
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.7, delay: 0.3 }}
          className="text-5xl md:text-7xl font-extrabold leading-tight mb-8 gradient-text-purple"
        >
          Scaling Intelligence.
        </motion.h1>

        {/* Subheadline */}
        <motion.p
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.45 }}
          className="text-lg md:text-xl text-white/60 max-w-2xl mx-auto mb-12 leading-relaxed"
        >
          We architect enterprise-grade AI ecosystems that transform your data
          into intelligent, scalable solutions — from strategy to deployment.
        </motion.p>

        {/* CTA Buttons */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, delay: 0.6 }}
          className="flex flex-col sm:flex-row items-center justify-center gap-4"
        >
          <a
            href="#cta"
            className="px-8 py-4 rounded-full bg-blue-electric text-white font-semibold text-base btn-glow"
          >
            Start Your Project
          </a>
          <a
            href="#services"
            className="px-8 py-4 rounded-full border border-white/20 text-white font-semibold text-base hover:border-white/40 hover:bg-white/5 transition-all duration-300"
          >
            Explore Solutions →
          </a>
        </motion.div>
      </div>

      {/* Scroll indicator */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 1.2 }}
        className="absolute bottom-8 left-1/2 -translate-x-1/2 flex flex-col items-center gap-2"
      >
        <span className="text-white/30 text-xs tracking-[0.3em] uppercase">
          Scroll to explore
        </span>
        <div className="w-px h-8 bg-gradient-to-b from-white/30 to-transparent" />
      </motion.div>
    </section>
  );
}
