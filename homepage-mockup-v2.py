"""
Dalaxi.com Homepage Visual Mockup V2
Inspired by tezeract.ai dark futuristic AI aesthetic
Brand Colors: #36187A (Primary Purple), #090909 (Black), #ffffff (White), #1b05bc (Electric Blue)
Fonts: Azonix Bold (headings), Poppins (body)
Style: Dark theme, glowing accents, glassmorphism, cosmic particles, gradient text
"""

from reportlab.lib.colors import HexColor, Color
from reportlab.pdfgen import canvas
import math
import random

# Brand colors
PURPLE = HexColor("#36187A")
BLACK = HexColor("#090909")
WHITE = HexColor("#ffffff")
BLUE = HexColor("#1b05bc")
DARK_BG = HexColor("#050508")
DARK_CARD = Color(0.08, 0.05, 0.15, alpha=1)
GLOW_PURPLE = HexColor("#7c3aed")
GLOW_BLUE = HexColor("#3b82f6")
MUTED_TEXT = Color(1, 1, 1, alpha=0.5)
BODY_TEXT = Color(1, 1, 1, alpha=0.7)
BORDER_GLOW = Color(0.48, 0.23, 0.93, alpha=0.3)

PAGE_WIDTH = 1200
PAGE_HEIGHT = 7600

random.seed(42)

def draw_gradient_rect(c, x, y, w, h, color1, color2, steps=60):
    step_h = h / steps
    for i in range(steps):
        r = color1.red + (color2.red - color1.red) * i / steps
        g = color1.green + (color2.green - color1.green) * i / steps
        b = color1.blue + (color2.blue - color1.blue) * i / steps
        c.setFillColor(Color(r, g, b))
        c.rect(x, y + h - (i + 1) * step_h, w, step_h + 1, fill=1, stroke=0)

def draw_glow_circle(c, cx, cy, radius, color, layers=5):
    for i in range(layers, 0, -1):
        alpha = 0.03 * i
        r_scale = 1 + (layers - i) * 0.4
        c.setFillColor(Color(color.red, color.green, color.blue, alpha=alpha))
        c.circle(cx, cy, radius * r_scale, fill=1, stroke=0)

def draw_stars(c, x, y, w, h, count=80):
    for _ in range(count):
        sx = x + random.random() * w
        sy = y + random.random() * h
        size = random.random() * 2 + 0.5
        alpha = random.random() * 0.6 + 0.1
        c.setFillColor(Color(1, 1, 1, alpha=alpha))
        c.circle(sx, sy, size, fill=1, stroke=0)

def draw_glass_card(c, x, y, w, h, radius=16, border_color=BORDER_GLOW):
    # Dark glass background
    c.setFillColor(Color(0.06, 0.03, 0.12, alpha=0.8))
    c.roundRect(x, y, w, h, radius, fill=1, stroke=0)
    # Border glow
    c.setStrokeColor(border_color)
    c.setLineWidth(1)
    c.roundRect(x, y, w, h, radius, fill=0, stroke=1)

def draw_gradient_text(c, text, x, y, font, size):
    """Simulate gradient text with purple color"""
    c.setFillColor(HexColor("#a78bfa"))
    c.setFont(font, size)
    c.drawString(x, y, text)

def draw_neon_line(c, x1, y1, x2, y2, color=GLOW_PURPLE):
    for i in range(4, 0, -1):
        c.setStrokeColor(Color(color.red, color.green, color.blue, alpha=0.1 * i))
        c.setLineWidth(i * 2)
        c.line(x1, y1, x2, y2)
    c.setStrokeColor(Color(color.red, color.green, color.blue, alpha=0.8))
    c.setLineWidth(1)
    c.line(x1, y1, x2, y2)

def create_mockup():
    c = canvas.Canvas("E:/Dalaxi/Claudie-web/dalaxi-website/Dalaxi-Homepage-V2.pdf",
                       pagesize=(PAGE_WIDTH, PAGE_HEIGHT))

    # Full page dark background
    c.setFillColor(DARK_BG)
    c.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=1, stroke=0)

    current_y = PAGE_HEIGHT

    # =========================================================
    # NAVIGATION - Floating glass nav
    # =========================================================
    nav_height = 70
    current_y -= nav_height - 10
    # Glass nav bar
    nav_margin = 40
    draw_glass_card(c, nav_margin, current_y, PAGE_WIDTH - 2 * nav_margin, nav_height - 20, 35)

    # Logo
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 24)
    c.drawString(80, current_y + 17, "DALAXI")

    # Accent dot after logo
    c.setFillColor(GLOW_PURPLE)
    c.circle(157, current_y + 22, 4, fill=1, stroke=0)

    # Nav links
    c.setFillColor(Color(1, 1, 1, alpha=0.7))
    c.setFont("Helvetica", 13)
    nav_items = ["Solutions", "Industries", "Technology", "Case Studies", "About"]
    nav_x = 380
    for item in nav_items:
        c.drawString(nav_x, current_y + 18, item)
        nav_x += 110

    # CTA - glowing button
    btn_x = 980
    c.setFillColor(PURPLE)
    c.roundRect(btn_x, current_y + 8, 140, 36, 18, fill=1, stroke=0)
    # Glow effect
    c.setFillColor(Color(0.21, 0.09, 0.48, alpha=0.3))
    c.roundRect(btn_x - 3, current_y + 5, 146, 42, 21, fill=1, stroke=0)
    c.setFillColor(PURPLE)
    c.roundRect(btn_x, current_y + 8, 140, 36, 18, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(btn_x + 70, current_y + 20, "Let's Talk")

    current_y -= 20

    # =========================================================
    # HERO SECTION - Dark cosmic with glowing orbs
    # =========================================================
    hero_height = 780
    current_y -= hero_height

    # Background orbs / nebula effects
    draw_glow_circle(c, 900, current_y + 500, 120, HexColor("#36187A"), 8)
    draw_glow_circle(c, 1050, current_y + 350, 80, HexColor("#1b05bc"), 6)
    draw_glow_circle(c, 150, current_y + 250, 100, HexColor("#1b05bc"), 7)
    draw_glow_circle(c, 600, current_y + 650, 60, HexColor("#36187A"), 5)

    # Stars
    draw_stars(c, 0, current_y, PAGE_WIDTH, hero_height, 120)

    # Grid lines (subtle)
    c.setStrokeColor(Color(1, 1, 1, alpha=0.03))
    c.setLineWidth(0.3)
    for i in range(0, PAGE_WIDTH, 80):
        c.line(i, current_y, i, current_y + hero_height)
    for i in range(0, hero_height, 80):
        c.line(0, current_y + i, PAGE_WIDTH, current_y + i)

    # Badge
    c.setFillColor(Color(0.21, 0.09, 0.48, alpha=0.3))
    c.roundRect(PAGE_WIDTH / 2 - 140, current_y + hero_height - 130, 280, 32, 16, fill=1, stroke=0)
    c.setStrokeColor(Color(0.48, 0.23, 0.93, alpha=0.5))
    c.setLineWidth(0.5)
    c.roundRect(PAGE_WIDTH / 2 - 140, current_y + hero_height - 130, 280, 32, 16, fill=0, stroke=1)
    c.setFillColor(HexColor("#a78bfa"))
    c.setFont("Helvetica", 11)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + hero_height - 120, "Powered by AI  |  Built for Enterprises")

    # Main headline - centered
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 62)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + hero_height - 210, "Simplifying Complexity.")

    # Gradient accent line
    c.setFont("Helvetica-Bold", 62)
    c.setFillColor(HexColor("#a78bfa"))
    c.drawCentredString(PAGE_WIDTH / 2, current_y + hero_height - 280, "Scaling Intelligence.")

    # Subheadline
    c.setFillColor(Color(1, 1, 1, alpha=0.6))
    c.setFont("Helvetica", 18)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + hero_height - 340,
                        "We architect enterprise-grade AI ecosystems that transform data into")
    c.drawCentredString(PAGE_WIDTH / 2, current_y + hero_height - 365,
                        "intelligent, scalable solutions for global businesses.")

    # CTA Buttons - centered
    btn_y = current_y + hero_height - 440
    # Primary glow button
    c.setFillColor(Color(0.1, 0.02, 0.74, alpha=0.3))
    c.roundRect(PAGE_WIDTH / 2 - 245, btn_y - 5, 230, 60, 30, fill=1, stroke=0)
    c.setFillColor(BLUE)
    c.roundRect(PAGE_WIDTH / 2 - 240, btn_y, 220, 50, 25, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 15)
    c.drawCentredString(PAGE_WIDTH / 2 - 130, btn_y + 17, "Start Your Project")

    # Ghost button
    c.setStrokeColor(Color(1, 1, 1, alpha=0.3))
    c.setLineWidth(1)
    c.roundRect(PAGE_WIDTH / 2 + 20, btn_y, 220, 50, 25, fill=0, stroke=1)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 15)
    c.drawCentredString(PAGE_WIDTH / 2 + 130, btn_y + 17, "Explore Solutions")

    # Scroll indicator
    c.setFillColor(Color(1, 1, 1, alpha=0.3))
    c.setFont("Helvetica", 11)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + 60, "SCROLL TO EXPLORE")
    # Arrow
    c.setStrokeColor(Color(1, 1, 1, alpha=0.3))
    c.setLineWidth(1)
    c.line(PAGE_WIDTH / 2, current_y + 50, PAGE_WIDTH / 2, current_y + 25)
    c.line(PAGE_WIDTH / 2 - 6, current_y + 32, PAGE_WIDTH / 2, current_y + 22)
    c.line(PAGE_WIDTH / 2 + 6, current_y + 32, PAGE_WIDTH / 2, current_y + 22)

    # =========================================================
    # STATS BAR - Floating glass
    # =========================================================
    stats_height = 120
    current_y -= stats_height
    draw_glass_card(c, 60, current_y + 10, PAGE_WIDTH - 120, stats_height - 20, 20)

    stats = [
        ("150+", "Enterprise Clients"),
        ("$2B+", "Revenue Impact"),
        ("98%", "Client Retention"),
        ("15+", "Countries"),
        ("500+", "Projects Delivered"),
    ]
    stat_x = 120
    stat_spacing = (PAGE_WIDTH - 240) / len(stats)
    for idx, (val, label) in enumerate(stats):
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 32)
        c.drawCentredString(stat_x + stat_spacing * idx + stat_spacing / 2, current_y + 55, val)
        c.setFillColor(MUTED_TEXT)
        c.setFont("Helvetica", 12)
        c.drawCentredString(stat_x + stat_spacing * idx + stat_spacing / 2, current_y + 30, label)

        # Divider (except last)
        if idx < len(stats) - 1:
            div_x = stat_x + stat_spacing * (idx + 1)
            c.setStrokeColor(Color(1, 1, 1, alpha=0.1))
            c.setLineWidth(1)
            c.line(div_x, current_y + 25, div_x, current_y + 80)

    # =========================================================
    # TRUSTED BY - Minimal logo strip
    # =========================================================
    trust_height = 100
    current_y -= trust_height

    c.setFillColor(MUTED_TEXT)
    c.setFont("Helvetica", 12)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + trust_height - 20, "TRUSTED BY LEADING ENTERPRISES")

    logo_x = 80
    logo_spacing = (PAGE_WIDTH - 160) / 7
    logos = ["Microsoft", "AWS", "Unilever", "Nestl\u00e9", "Jazz", "HBL", "Engro"]
    for idx, name in enumerate(logos):
        lx = logo_x + logo_spacing * idx + logo_spacing / 2
        c.setFillColor(Color(1, 1, 1, alpha=0.25))
        c.setFont("Helvetica-Bold", 14)
        c.drawCentredString(lx, current_y + 25, name)

    # Separator
    draw_neon_line(c, 100, current_y, PAGE_WIDTH - 100, current_y, GLOW_PURPLE)

    # =========================================================
    # SERVICES SECTION - Glass cards with glow
    # =========================================================
    services_height = 1200
    current_y -= services_height

    # Background orbs
    draw_glow_circle(c, 100, current_y + 600, 150, HexColor("#1b05bc"), 6)
    draw_glow_circle(c, 1100, current_y + 800, 100, HexColor("#36187A"), 5)
    draw_stars(c, 0, current_y, PAGE_WIDTH, services_height, 40)

    # Section label
    c.setFillColor(HexColor("#a78bfa"))
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + services_height - 50, "/ /  O U R   S E R V I C E S")

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 46)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + services_height - 105, "What We Build")

    c.setFillColor(BODY_TEXT)
    c.setFont("Helvetica", 16)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + services_height - 140,
                        "End-to-end enterprise solutions powered by artificial intelligence")

    services = [
        {
            "icon": "{ }",
            "title": "Custom Software\nDevelopment",
            "desc": "Enterprise ERP systems, data management\nplatforms, CRM solutions, and bespoke\napplications engineered for scale.",
            "tags": ["ERP", "SaaS", "APIs", "Cloud-Native"],
            "glow": HexColor("#36187A")
        },
        {
            "icon": "< / >",
            "title": "Web & Application\nEngineering",
            "desc": "High-performance websites, progressive\nweb apps, and cloud-native platforms\nbuilt with modern architecture.",
            "tags": ["React", "Next.js", "Node", "AWS"],
            "glow": HexColor("#1b05bc")
        },
        {
            "icon": "\u2666 AI",
            "title": "AI & Intelligent\nAutomation",
            "desc": "Machine learning, NLP, computer vision,\nRPA, and predictive analytics that\ntransform operations at scale.",
            "tags": ["ML/AI", "RPA", "NLP", "GenAI"],
            "glow": HexColor("#7c3aed")
        },
        {
            "icon": "\u25cb UX",
            "title": "Digital Experience\n& CX Design",
            "desc": "User experience strategy, interface design,\ncustomer journey mapping, and design\nsystems that drive conversions.",
            "tags": ["UX/UI", "CX", "Design Systems", "Figma"],
            "glow": HexColor("#36187A")
        },
        {
            "icon": "\u25b6 AD",
            "title": "Programmatic\nAdvertising & MarTech",
            "desc": "AI-optimized programmatic campaigns,\nreal-time bidding, attribution modeling,\nand marketing automation at scale.",
            "tags": ["DSP", "RTB", "DMP", "CDP"],
            "glow": HexColor("#1b05bc")
        },
        {
            "icon": "\u2191 SEO",
            "title": "Advanced Technical\nSEO & Analytics",
            "desc": "Enterprise technical SEO, structured data\narchitecture, Core Web Vitals optimization,\nand data-driven growth analytics.",
            "tags": ["Tech SEO", "Schema", "Analytics", "GA4"],
            "glow": HexColor("#7c3aed")
        },
    ]

    card_w = 350
    card_h = 300
    gap = 30
    start_x = (PAGE_WIDTH - (3 * card_w + 2 * gap)) / 2
    start_y = current_y + services_height - 200

    for idx, svc in enumerate(services):
        col = idx % 3
        row = idx // 3
        cx = start_x + col * (card_w + gap)
        cy = start_y - row * (card_h + gap) - card_h

        # Glow behind card
        draw_glow_circle(c, cx + card_w / 2, cy + card_h / 2, 80, svc["glow"], 4)

        # Glass card
        draw_glass_card(c, cx, cy, card_w, card_h, 16)

        # Top glow accent line
        c.setFillColor(Color(svc["glow"].red, svc["glow"].green, svc["glow"].blue, alpha=0.6))
        c.roundRect(cx + card_w / 2 - 40, cy + card_h - 2, 80, 2, 1, fill=1, stroke=0)

        # Icon
        c.setFillColor(HexColor("#a78bfa"))
        c.setFont("Helvetica-Bold", 18)
        c.drawString(cx + 28, cy + card_h - 50, svc["icon"])

        # Title
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 20)
        title_lines = svc["title"].split("\n")
        for i, line in enumerate(title_lines):
            c.drawString(cx + 28, cy + card_h - 85 - i * 25, line)

        # Description
        c.setFillColor(BODY_TEXT)
        c.setFont("Helvetica", 12)
        desc_lines = svc["desc"].split("\n")
        for i, line in enumerate(desc_lines):
            c.drawString(cx + 28, cy + card_h - 150 - i * 18, line)

        # Tags
        tag_x = cx + 28
        for tag in svc["tags"]:
            tag_w = len(tag) * 7 + 18
            c.setFillColor(Color(0.21, 0.09, 0.48, alpha=0.3))
            c.roundRect(tag_x, cy + 22, tag_w, 26, 13, fill=1, stroke=0)
            c.setStrokeColor(Color(0.48, 0.23, 0.93, alpha=0.3))
            c.setLineWidth(0.5)
            c.roundRect(tag_x, cy + 22, tag_w, 26, 13, fill=0, stroke=1)
            c.setFillColor(HexColor("#c4b5fd"))
            c.setFont("Helvetica", 10)
            c.drawCentredString(tag_x + tag_w / 2, cy + 30, tag)
            tag_x += tag_w + 8

    # =========================================================
    # WHY DALAXI - Split layout with glass panel
    # =========================================================
    why_height = 800
    current_y -= why_height

    draw_glow_circle(c, 900, current_y + 400, 200, HexColor("#36187A"), 8)
    draw_glow_circle(c, 950, current_y + 300, 100, HexColor("#1b05bc"), 5)
    draw_stars(c, 600, current_y, 600, why_height, 30)

    # Section label
    c.setFillColor(HexColor("#a78bfa"))
    c.setFont("Helvetica-Bold", 13)
    c.drawString(80, current_y + why_height - 60, "/ /  W H Y   D A L A X I")

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 46)
    c.drawString(80, current_y + why_height - 120, "The Enterprise")
    c.setFillColor(HexColor("#a78bfa"))
    c.setFont("Helvetica-Bold", 46)
    c.drawString(80, current_y + why_height - 175, "Edge.")

    c.setFillColor(BODY_TEXT)
    c.setFont("Helvetica", 16)
    c.drawString(80, current_y + why_height - 225,
                 "We don't just build software \u2014 we architect")
    c.drawString(80, current_y + why_height - 248,
                 "competitive advantage through intelligent")
    c.drawString(80, current_y + why_height - 271,
                 "systems designed for your industry.")

    # Differentiators with neon numbers
    differentiators = [
        ("01", "Industry-Specific Expertise",
         "Deep domain knowledge in BFSI, healthcare,\nretail, manufacturing, and telecom."),
        ("02", "AI-First Architecture",
         "Every solution leverages AI for smarter\nautomation and predictive insights."),
        ("03", "End-to-End Delivery",
         "Strategy to deployment to managed services \u2014\none partner for total transformation."),
        ("04", "Enterprise-Grade Security",
         "SOC 2 compliant, zero-trust architecture,\nand full data sovereignty."),
    ]

    diff_y = current_y + why_height - 340
    for num, title, desc in differentiators:
        # Number with glow
        c.setFillColor(HexColor("#7c3aed"))
        c.setFont("Helvetica-Bold", 24)
        c.drawString(80, diff_y, num)

        # Neon dot
        c.setFillColor(GLOW_PURPLE)
        c.circle(115, diff_y + 8, 3, fill=1, stroke=0)

        # Title
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 18)
        c.drawString(140, diff_y, title)

        # Desc
        c.setFillColor(Color(1, 1, 1, alpha=0.5))
        c.setFont("Helvetica", 12)
        lines = desc.split("\n")
        for i, line in enumerate(lines):
            c.drawString(140, diff_y - 22 - i * 16, line)

        diff_y -= 105

    # Right side - Glass metrics panel
    draw_glass_card(c, 660, current_y + 120, 460, 450, 20)

    # Metrics inside panel
    metrics = [
        ("99.9%", "Uptime SLA", HexColor("#a78bfa")),
        ("40%", "Avg Cost Reduction", HexColor("#60a5fa")),
        ("3x", "Faster Delivery", HexColor("#a78bfa")),
        ("24/7", "Dedicated Support", HexColor("#60a5fa")),
    ]
    met_y = current_y + 500
    for val, label, accent in metrics:
        # Value
        c.setFillColor(accent)
        c.setFont("Helvetica-Bold", 38)
        c.drawString(710, met_y, val)

        # Label
        c.setFillColor(Color(1, 1, 1, alpha=0.5))
        c.setFont("Helvetica", 14)
        c.drawString(710, met_y - 25, label)

        # Subtle line
        c.setStrokeColor(Color(1, 1, 1, alpha=0.06))
        c.setLineWidth(1)
        c.line(710, met_y - 40, 1070, met_y - 40)

        met_y -= 95

    # =========================================================
    # INDUSTRIES - Horizontal scroll-style cards
    # =========================================================
    ind_height = 650
    current_y -= ind_height

    draw_neon_line(c, 100, current_y + ind_height, PAGE_WIDTH - 100, current_y + ind_height, GLOW_PURPLE)
    draw_stars(c, 0, current_y, PAGE_WIDTH, ind_height, 25)

    c.setFillColor(HexColor("#a78bfa"))
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + ind_height - 60, "/ /  I N D U S T R I E S")

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 46)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + ind_height - 115, "Sectors We Transform")

    industries = [
        ("Banking &\nFinance", "Digital banking, fintech,\nfraud detection, compliance"),
        ("Healthcare", "EMR, telemedicine,\nclinical AI, HIPAA"),
        ("Retail &\nE-Commerce", "Omnichannel, inventory\nAI, personalization"),
        ("Manufacturing", "Smart factory, supply\nchain, predictive IoT"),
        ("Telecom\n& Media", "Network AI, OTT,\nsubscriber analytics"),
        ("Energy &\nUtilities", "Smart grid, renewables,\nasset management"),
    ]

    ind_card_w = 170
    ind_card_h = 280
    ind_gap = 15
    ind_start_x = (PAGE_WIDTH - (6 * ind_card_w + 5 * ind_gap)) / 2
    ind_base_y = current_y + ind_height - 200

    for idx, (title, desc) in enumerate(industries):
        ix = ind_start_x + idx * (ind_card_w + ind_gap)
        iy = ind_base_y - ind_card_h

        draw_glass_card(c, ix, iy, ind_card_w, ind_card_h, 12,
                       Color(0.48, 0.23, 0.93, alpha=0.15 + idx * 0.03))

        # Top gradient bar
        c.setFillColor(Color(0.21, 0.09, 0.48, alpha=0.6))
        c.roundRect(ix, iy + ind_card_h - 70, ind_card_w, 70, 12, fill=1, stroke=0)
        # Fix bottom corners
        c.setFillColor(Color(0.21, 0.09, 0.48, alpha=0.6))
        c.rect(ix, iy + ind_card_h - 70, ind_card_w, 20, fill=1, stroke=0)

        # Industry icon placeholder
        c.setFillColor(Color(1, 1, 1, alpha=0.3))
        c.setFont("Helvetica", 28)
        c.drawCentredString(ix + ind_card_w / 2, iy + ind_card_h - 55, "\u25C6")

        # Title
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 15)
        tlines = title.split("\n")
        for i, tl in enumerate(tlines):
            c.drawCentredString(ix + ind_card_w / 2, iy + ind_card_h - 105 - i * 19, tl)

        # Description
        c.setFillColor(Color(1, 1, 1, alpha=0.5))
        c.setFont("Helvetica", 10.5)
        dlines = desc.split("\n")
        for i, dl in enumerate(dlines):
            c.drawCentredString(ix + ind_card_w / 2, iy + ind_card_h - 160 - i * 15, dl)

        # Bottom accent
        c.setFillColor(HexColor("#7c3aed"))
        c.circle(ix + ind_card_w / 2, iy + 25, 4, fill=1, stroke=0)

    # =========================================================
    # THE DALAXI FRAMEWORK - Process steps
    # =========================================================
    fw_height = 600
    current_y -= fw_height

    draw_glow_circle(c, 600, current_y + 300, 200, HexColor("#36187A"), 6)

    c.setFillColor(HexColor("#a78bfa"))
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + fw_height - 50, "/ /  O U R   P R O C E S S")

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 46)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + fw_height - 105, "The Dalaxi Framework")

    c.setFillColor(BODY_TEXT)
    c.setFont("Helvetica", 16)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + fw_height - 140,
                        "Our 4-phase methodology ensures predictable, scalable outcomes")

    phases = [
        ("DISCOVER", "Deep-dive into business\nprocesses, pain points,\nand technology stack"),
        ("ARCHITECT", "Design scalable solutions\nwith security-first\nintegration strategy"),
        ("ENGINEER", "Agile sprints with CI/CD,\nautomated testing,\nand quality gates"),
        ("OPTIMIZE", "AI-driven monitoring,\ncontinuous improvement,\nand managed services"),
    ]

    phase_w = 240
    phase_gap = 32
    phase_start_x = (PAGE_WIDTH - (4 * phase_w + 3 * phase_gap)) / 2
    phase_card_h = 300

    for idx, (title, desc) in enumerate(phases):
        px = phase_start_x + idx * (phase_w + phase_gap)
        py = current_y + fw_height - 210 - phase_card_h

        draw_glass_card(c, px, py, phase_w, phase_card_h, 16)

        # Phase number - large glowing
        c.setFillColor(Color(0.21, 0.09, 0.48, alpha=0.4))
        c.circle(px + phase_w / 2, py + phase_card_h - 55, 35, fill=1, stroke=0)
        c.setStrokeColor(Color(0.48, 0.23, 0.93, alpha=0.5))
        c.setLineWidth(1)
        c.circle(px + phase_w / 2, py + phase_card_h - 55, 35, fill=0, stroke=1)

        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 22)
        c.drawCentredString(px + phase_w / 2, py + phase_card_h - 63, str(idx + 1))

        # Title
        c.setFillColor(HexColor("#a78bfa"))
        c.setFont("Helvetica-Bold", 17)
        c.drawCentredString(px + phase_w / 2, py + phase_card_h - 110, title)

        # Description
        c.setFillColor(BODY_TEXT)
        c.setFont("Helvetica", 12)
        dlines = desc.split("\n")
        for i, dl in enumerate(dlines):
            c.drawCentredString(px + phase_w / 2, py + phase_card_h - 145 - i * 18, dl)

        # Connection arrow
        if idx < 3:
            ax = px + phase_w + 4
            c.setFillColor(HexColor("#7c3aed"))
            c.setFont("Helvetica-Bold", 20)
            c.drawCentredString(ax + phase_gap / 2, py + phase_card_h - 55, "\u2192")

    # =========================================================
    # CASE STUDY - Full-width glass panel
    # =========================================================
    case_height = 550
    current_y -= case_height

    draw_neon_line(c, 100, current_y + case_height, PAGE_WIDTH - 100, current_y + case_height, GLOW_PURPLE)
    draw_glow_circle(c, 200, current_y + 300, 150, HexColor("#1b05bc"), 6)
    draw_glow_circle(c, 1000, current_y + 200, 120, HexColor("#36187A"), 5)

    c.setFillColor(HexColor("#a78bfa"))
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + case_height - 50, "/ /  C A S E   S T U D Y")

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 38)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + case_height - 105,
                        "Enterprise Digital Transformation")

    # Large glass case study card
    draw_glass_card(c, 80, current_y + 60, PAGE_WIDTH - 160, 350, 20)

    # Metrics row
    case_metrics = [
        ("60%", "Cost Reduction"),
        ("3x", "Processing Speed"),
        ("$50M+", "Revenue Impact"),
        ("99.99%", "System Uptime"),
    ]

    cm_x = 150
    cm_spacing = (PAGE_WIDTH - 300) / 4
    for idx, (val, label) in enumerate(case_metrics):
        x = cm_x + cm_spacing * idx + cm_spacing / 2

        c.setFillColor(HexColor("#a78bfa"))
        c.setFont("Helvetica-Bold", 44)
        c.drawCentredString(x, current_y + 310, val)

        c.setFillColor(MUTED_TEXT)
        c.setFont("Helvetica", 13)
        c.drawCentredString(x, current_y + 280, label)

    # Quote
    c.setFillColor(Color(1, 1, 1, alpha=0.8))
    c.setFont("Helvetica-Oblique", 16)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + 200,
                        '"Dalaxi became a strategic technology partner that fundamentally')
    c.drawCentredString(PAGE_WIDTH / 2, current_y + 178,
                        'changed how we operate and compete."')

    c.setFillColor(MUTED_TEXT)
    c.setFont("Helvetica", 13)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + 140,
                        "\u2014 CTO, Fortune 500 Enterprise Client")

    # View more link
    c.setFillColor(HexColor("#a78bfa"))
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + 90, "View All Case Studies  \u2192")

    # =========================================================
    # TECHNOLOGY PARTNERS
    # =========================================================
    partners_height = 250
    current_y -= partners_height

    c.setFillColor(HexColor("#a78bfa"))
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + partners_height - 40, "/ /  T E C H   S T A C K")

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 36)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + partners_height - 85,
                        "Built on World-Class Technology")

    partners = ["Microsoft", "AWS", "Google Cloud", "Salesforce", "SAP", "Oracle", "OpenAI"]
    part_spacing = (PAGE_WIDTH - 160) / len(partners)
    for idx, p in enumerate(partners):
        px = 80 + part_spacing * idx + part_spacing / 2
        # Glass pill
        pw = len(p) * 9 + 30
        draw_glass_card(c, px - pw / 2, current_y + 30, pw, 45, 22)
        c.setFillColor(Color(1, 1, 1, alpha=0.6))
        c.setFont("Helvetica-Bold", 12)
        c.drawCentredString(px, current_y + 46, p)

    # =========================================================
    # CTA SECTION
    # =========================================================
    cta_height = 450
    current_y -= cta_height

    draw_neon_line(c, 100, current_y + cta_height, PAGE_WIDTH - 100, current_y + cta_height, GLOW_PURPLE)

    # Big ambient glow
    draw_glow_circle(c, PAGE_WIDTH / 2, current_y + cta_height / 2, 300, HexColor("#36187A"), 10)
    draw_stars(c, 0, current_y, PAGE_WIDTH, cta_height, 40)

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 50)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + cta_height - 140, "Ready to Build the")
    c.setFillColor(HexColor("#a78bfa"))
    c.setFont("Helvetica-Bold", 50)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + cta_height - 200, "Future?")

    c.setFillColor(BODY_TEXT)
    c.setFont("Helvetica", 17)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + cta_height - 250,
                        "Let's discuss how Dalaxi can architect the intelligent")
    c.drawCentredString(PAGE_WIDTH / 2, current_y + cta_height - 275,
                        "systems your enterprise needs to lead.")

    # CTA buttons
    btn_y = current_y + cta_height - 350
    # Primary
    c.setFillColor(Color(0.1, 0.02, 0.74, alpha=0.3))
    c.roundRect(PAGE_WIDTH / 2 - 235, btn_y - 5, 220, 60, 30, fill=1, stroke=0)
    c.setFillColor(BLUE)
    c.roundRect(PAGE_WIDTH / 2 - 230, btn_y, 210, 50, 25, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 15)
    c.drawCentredString(PAGE_WIDTH / 2 - 125, btn_y + 17, "Get Free Assessment")

    # Secondary
    c.setStrokeColor(Color(1, 1, 1, alpha=0.3))
    c.setLineWidth(1)
    c.roundRect(PAGE_WIDTH / 2 + 20, btn_y, 210, 50, 25, fill=0, stroke=1)
    c.setFillColor(WHITE)
    c.drawCentredString(PAGE_WIDTH / 2 + 125, btn_y + 17, "Schedule a Call")

    # =========================================================
    # FOOTER
    # =========================================================
    footer_height = 380
    current_y -= footer_height

    # Footer top line
    draw_neon_line(c, 60, current_y + footer_height, PAGE_WIDTH - 60, current_y + footer_height, GLOW_PURPLE)

    # Logo
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 28)
    c.drawString(80, current_y + footer_height - 60, "DALAXI")
    c.setFillColor(GLOW_PURPLE)
    c.circle(167, current_y + footer_height - 53, 4, fill=1, stroke=0)

    c.setFillColor(MUTED_TEXT)
    c.setFont("Helvetica", 13)
    c.drawString(80, current_y + footer_height - 90, "Simplifying Complexity. Scaling Intelligence.")

    # Footer columns
    footer_cols = [
        ("Solutions", ["Custom Software", "Web Engineering", "AI & Automation",
                       "Digital CX", "Programmatic Ads", "Technical SEO"]),
        ("Industries", ["Banking & Finance", "Healthcare", "Retail & E-Commerce",
                        "Manufacturing", "Telecom & Media", "Energy"]),
        ("Company", ["About Us", "Leadership", "Careers", "Case Studies",
                     "Blog", "Contact"]),
        ("Connect", ["LinkedIn", "Twitter / X", "GitHub",
                     "info@dalaxi.com", "+92-XXX-XXXXXXX", "Lahore, Pakistan"]),
    ]

    col_x = 400
    for title, items in footer_cols:
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 14)
        c.drawString(col_x, current_y + footer_height - 55, title)

        c.setFont("Helvetica", 12)
        item_y = current_y + footer_height - 85
        for item in items:
            c.setFillColor(Color(1, 1, 1, alpha=0.4))
            c.drawString(col_x, item_y, item)
            item_y -= 24
        col_x += 190

    # Copyright
    c.setStrokeColor(Color(1, 1, 1, alpha=0.06))
    c.setLineWidth(1)
    c.line(60, current_y + 50, PAGE_WIDTH - 60, current_y + 50)

    c.setFillColor(Color(1, 1, 1, alpha=0.3))
    c.setFont("Helvetica", 11)
    c.drawString(80, current_y + 22, "\u00a9 2024-2026 Dalaxi. All rights reserved.")
    c.drawRightString(PAGE_WIDTH - 80, current_y + 22,
                      "Privacy Policy  |  Terms of Service  |  Cookie Policy")

    c.save()
    print("V2 Mockup saved successfully!")

if __name__ == "__main__":
    create_mockup()
