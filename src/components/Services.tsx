"use client";

import { motion } from "framer-motion";

const services = [
  {
    icon: "⚙",
    title: "Enterprise Software Development",
    desc: "Custom ERP systems, data management platforms, CRM solutions, and cloud-native applications built for scale.",
    tags: ["ERP", "SaaS", "Cloud", "APIs"],
  },
  {
    icon: "⟨/⟩",
    title: "Web & Application Engineering",
    desc: "High-performance websites, progressive web apps, e-commerce platforms, and microservices architectures.",
    tags: ["React", "Next.js", "Node", "AWS"],
  },
  {
    icon: "◈",
    title: "AI & Intelligent Automation",
    desc: "Machine learning models, NLP pipelines, computer vision, RPA, and generative AI integration for operations.",
    tags: ["ML/AI", "RPA", "NLP", "GenAI"],
  },
  {
    icon: "◯",
    title: "Digital Experience & CX Design",
    desc: "User research, UX/UI design, customer journey orchestration, and design systems that drive conversions.",
    tags: ["UX/UI", "CX", "Figma", "Design"],
  },
  {
    icon: "▶",
    title: "Programmatic Advertising & MarTech",
    desc: "AI-optimized programmatic campaigns, real-time bidding, attribution modeling, and marketing automation at scale.",
    tags: ["DSP", "RTB", "DMP", "CDP"],
  },
  {
    icon: "↑",
    title: "Advanced Technical SEO & Growth",
    desc: "Enterprise technical SEO, schema architecture, Core Web Vitals optimization, and data-driven growth analytics.",
    tags: ["SEO", "Schema", "GA4", "CRO"],
  },
];

const cardVariants = {
  hidden: { opacity: 0, y: 40 },
  visible: (i: number) => ({
    opacity: 1,
    y: 0,
    transition: { duration: 0.5, delay: i * 0.1 },
  }),
};

export default function Services() {
  return (
    <section id="services" className="relative z-10 py-24 px-6">
      {/* Ambient nebulae */}
      <div className="nebula nebula-blue w-[400px] h-[400px] -left-40 top-0 absolute" />
      <div className="nebula nebula-purple w-[350px] h-[350px] -right-40 bottom-0 absolute" />

      <div className="max-w-[1300px] mx-auto">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="text-center mb-16"
        >
          <span className="text-purple-light text-sm font-semibold tracking-[0.2em] uppercase">
            // Services
          </span>
          <h2 className="text-4xl md:text-5xl font-bold text-white mt-4 mb-4">
            What We Build
          </h2>
          <p className="text-white/60 text-lg max-w-xl mx-auto">
            End-to-end enterprise solutions from custom software to AI-driven
            automation
          </p>
        </motion.div>

        {/* Cards Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-7">
          {services.map((svc, idx) => (
            <motion.div
              key={svc.title}
              custom={idx}
              initial="hidden"
              whileInView="visible"
              viewport={{ once: true }}
              variants={cardVariants}
              className="glass-card card-hover p-7 relative overflow-hidden group"
            >
              {/* Top accent */}
              <div className="absolute top-0 left-1/2 -translate-x-1/2 w-20 h-[2px] bg-gradient-to-r from-transparent via-purple-glow/60 to-transparent" />

              {/* Icon */}
              <div className="w-14 h-14 rounded-xl bg-purple-deep/25 border border-purple-glow/20 flex items-center justify-center mb-5 group-hover:border-purple-glow/40 transition-colors">
                <span className="text-purple-light text-xl">{svc.icon}</span>
              </div>

              {/* Title */}
              <h3 className="text-xl font-bold text-white mb-3">
                {svc.title}
              </h3>

              {/* Description */}
              <p className="text-white/55 text-sm leading-relaxed mb-6">
                {svc.desc}
              </p>

              {/* Tags */}
              <div className="flex flex-wrap gap-2">
                {svc.tags.map((tag) => (
                  <span
                    key={tag}
                    className="px-3 py-1.5 rounded-full text-xs text-purple-300 bg-purple-deep/25 border border-purple-glow/20"
                  >
                    {tag}
                  </span>
                ))}
              </div>
            </motion.div>
          ))}
        </div>
      </div>

      {/* Glow divider */}
      <div className="glow-line max-w-[1200px] mx-auto mt-24" />
    </section>
  );
}
