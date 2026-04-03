const footerCols = [
  {
    title: "Solutions",
    links: [
      "Enterprise Software",
      "Web Engineering",
      "AI & Automation",
      "Digital CX Design",
      "Programmatic Ads",
      "Technical SEO",
    ],
  },
  {
    title: "Industries",
    links: [
      "Banking & Finance",
      "Healthcare",
      "Retail & Commerce",
      "Manufacturing",
      "Telecom & Media",
      "Energy & Utilities",
    ],
  },
  {
    title: "Company",
    links: [
      "About Dalaxi",
      "Leadership Team",
      "Careers",
      "Case Studies",
      "Blog & Insights",
      "Contact Us",
    ],
  },
  {
    title: "Connect",
    links: [
      "info@dalaxi.com",
      "+92-XXX-XXXXXXX",
      "Lahore, Pakistan",
      "Dubai, UAE (Coming)",
      "LinkedIn",
      "GitHub",
    ],
  },
];

export default function Footer() {
  return (
    <footer className="relative z-10 border-t border-white/8">
      <div className="max-w-[1300px] mx-auto px-6 pt-16 pb-8">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-6 gap-10 mb-14">
          {/* Brand Column */}
          <div className="lg:col-span-2">
            <div className="flex items-center gap-1 mb-4">
              <span className="text-white font-extrabold text-2xl tracking-wider">
                DALAXI
              </span>
              <span className="w-2 h-2 rounded-full bg-purple-light inline-block -mt-2" />
            </div>
            <p className="text-white/40 text-sm leading-relaxed mb-6 max-w-xs">
              Simplifying Complexity. Scaling Intelligence.
            </p>
            <div className="flex items-center gap-4">
              {["LI", "X", "GH", "YT"].map((social) => (
                <a
                  key={social}
                  href="#"
                  className="w-9 h-9 rounded-full bg-white/5 border border-white/10 flex items-center justify-center text-white/30 text-xs font-bold hover:border-purple-glow/40 hover:text-white/60 transition-all"
                >
                  {social}
                </a>
              ))}
            </div>
          </div>

          {/* Link Columns */}
          {footerCols.map((col) => (
            <div key={col.title}>
              <h4 className="text-white font-bold text-sm mb-4">
                {col.title}
              </h4>
              <ul className="space-y-2.5">
                {col.links.map((link) => (
                  <li key={link}>
                    <a
                      href="#"
                      className="text-white/35 text-sm hover:text-white/60 transition-colors"
                    >
                      {link}
                    </a>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>

        {/* Bottom bar */}
        <div className="border-t border-white/6 pt-6 flex flex-col md:flex-row items-center justify-between gap-4">
          <p className="text-white/25 text-xs">
            &copy; 2024&ndash;2026 Dalaxi (Private) Limited. All rights
            reserved.
          </p>
          <div className="flex items-center gap-6">
            {["Privacy Policy", "Terms of Service", "Cookie Settings"].map(
              (item) => (
                <a
                  key={item}
                  href="#"
                  className="text-white/25 text-xs hover:text-white/40 transition-colors"
                >
                  {item}
                </a>
              )
            )}
          </div>
        </div>
      </div>
    </footer>
  );
}
