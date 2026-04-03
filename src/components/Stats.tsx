"use client";

import { motion } from "framer-motion";

const stats = [
  { value: "150+", label: "Enterprise Clients" },
  { value: "$2B+", label: "Revenue Impact" },
  { value: "98%", label: "Client Retention" },
  { value: "15+", label: "Countries Served" },
  { value: "500+", label: "Projects Delivered" },
];

export default function Stats() {
  return (
    <section className="relative z-10 -mt-6 px-4 sm:px-8">
      <motion.div
        initial={{ opacity: 0, y: 40 }}
        whileInView={{ opacity: 1, y: 0 }}
        viewport={{ once: true }}
        transition={{ duration: 0.7 }}
        className="glass-card-strong max-w-[1300px] mx-auto py-8 px-6 grid grid-cols-2 md:grid-cols-5 gap-6"
      >
        {stats.map((stat, idx) => (
          <div
            key={stat.label}
            className={`text-center ${
              idx < stats.length - 1
                ? "md:border-r md:border-white/8"
                : ""
            }`}
          >
            <div className="text-3xl md:text-4xl font-bold text-white mb-1">
              {stat.value}
            </div>
            <div className="text-sm text-white/40">{stat.label}</div>
          </div>
        ))}
      </motion.div>
    </section>
  );
}
