"""
Dalaxi.com Homepage Visual Mockup V3 — Brand Guide Aligned
Brand Colors: #36187A (Deep Purple), #090909 (Black), #ffffff (White), #1b05bc (Electric Blue)
Fonts: Azonix Bold (headings), Poppins (body)
Mood: Cosmic galaxy, data structures, futuristic wireframes, purple nebula
Style: tezeract.ai-inspired dark futuristic with Dalaxi's unique galaxy branding
"""

from reportlab.lib.colors import HexColor, Color
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
import math
import random

# ── Brand Colors ──────────────────────────────────────────
DEEP_PURPLE   = HexColor("#36187A")
BLACK         = HexColor("#090909")
WHITE         = HexColor("#ffffff")
ELECTRIC_BLUE = HexColor("#1b05bc")
BG_DARK       = HexColor("#06050E")  # near-black with purple undertone
ACCENT_LIGHT  = HexColor("#9D7BEA")  # lighter purple for accents
ACCENT_MID    = HexColor("#6B3FA0")  # mid purple
FAINT_PURPLE  = Color(0.21, 0.09, 0.48, alpha=0.12)
BODY_TEXT      = Color(1, 1, 1, alpha=0.65)
MUTED          = Color(1, 1, 1, alpha=0.40)
FAINT          = Color(1, 1, 1, alpha=0.08)

PAGE_W = 1440
PAGE_H = 9200

random.seed(99)

# ── Helpers ──────────────────────────────────────────────
def bg(c):
    c.setFillColor(BG_DARK)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

def nebula(c, cx, cy, r, color, layers=10):
    """Soft radial glow — simulates nebula / galaxy orb."""
    for i in range(layers, 0, -1):
        a = 0.022 * i
        sc = 1 + (layers - i) * 0.35
        c.setFillColor(Color(color.red, color.green, color.blue, alpha=a))
        c.circle(cx, cy, r * sc, fill=1, stroke=0)

def stars(c, x, y, w, h, n=100):
    for _ in range(n):
        sx = x + random.random() * w
        sy = y + random.random() * h
        sz = random.random() * 1.8 + 0.4
        a  = random.random() * 0.55 + 0.08
        c.setFillColor(Color(1, 1, 1, alpha=a))
        c.circle(sx, sy, sz, fill=1, stroke=0)

def grid_overlay(c, x, y, w, h, spacing=90):
    c.setStrokeColor(Color(1, 1, 1, alpha=0.025))
    c.setLineWidth(0.3)
    for i in range(int(w / spacing) + 1):
        c.line(x + i * spacing, y, x + i * spacing, y + h)
    for j in range(int(h / spacing) + 1):
        c.line(x, y + j * spacing, x + w, y + j * spacing)

def glass_card(c, x, y, w, h, r=16, border_alpha=0.18, fill_alpha=0.55):
    c.setFillColor(Color(0.04, 0.02, 0.10, alpha=fill_alpha))
    c.roundRect(x, y, w, h, r, fill=1, stroke=0)
    c.setStrokeColor(Color(0.40, 0.24, 0.80, alpha=border_alpha))
    c.setLineWidth(0.8)
    c.roundRect(x, y, w, h, r, fill=0, stroke=1)

def glow_line(c, x1, y1, x2, y2, color=DEEP_PURPLE, width=1):
    for i in range(5, 0, -1):
        c.setStrokeColor(Color(color.red, color.green, color.blue, alpha=0.06 * i))
        c.setLineWidth(width + i * 2.5)
        c.line(x1, y1, x2, y2)
    c.setStrokeColor(Color(color.red, color.green, color.blue, alpha=0.7))
    c.setLineWidth(width)
    c.line(x1, y1, x2, y2)

def pill_badge(c, cx, cy, text, w=None):
    if w is None:
        w = len(text) * 7.5 + 36
    h = 34
    x = cx - w / 2
    y = cy - h / 2
    c.setFillColor(Color(0.21, 0.09, 0.48, alpha=0.35))
    c.roundRect(x, y, w, h, h / 2, fill=1, stroke=0)
    c.setStrokeColor(Color(0.55, 0.35, 0.93, alpha=0.45))
    c.setLineWidth(0.6)
    c.roundRect(x, y, w, h, h / 2, fill=0, stroke=1)
    c.setFillColor(ACCENT_LIGHT)
    c.setFont("Helvetica", 11.5)
    c.drawCentredString(cx, cy - 4, text)

def cta_button(c, cx, cy, text, w=220, h=52, primary=True):
    x = cx - w / 2
    y = cy - h / 2
    if primary:
        # Outer glow
        c.setFillColor(Color(ELECTRIC_BLUE.red, ELECTRIC_BLUE.green, ELECTRIC_BLUE.blue, alpha=0.25))
        c.roundRect(x - 4, y - 4, w + 8, h + 8, h / 2 + 4, fill=1, stroke=0)
        # Button fill
        c.setFillColor(ELECTRIC_BLUE)
        c.roundRect(x, y, w, h, h / 2, fill=1, stroke=0)
        c.setFillColor(WHITE)
    else:
        c.setStrokeColor(Color(1, 1, 1, alpha=0.25))
        c.setLineWidth(1.2)
        c.roundRect(x, y, w, h, h / 2, fill=0, stroke=1)
        c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(cx, cy - 5, text)

def section_label(c, x, y, text):
    c.setFillColor(ACCENT_LIGHT)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(x, y, text)

def section_label_centered(c, y, text):
    c.setFillColor(ACCENT_LIGHT)
    c.setFont("Helvetica-Bold", 12)
    c.drawCentredString(PAGE_W / 2, y, text)

def heading(c, x, y, text, size=48, color=WHITE, centered=False):
    c.setFillColor(color)
    c.setFont("Helvetica-Bold", size)
    if centered:
        c.drawCentredString(PAGE_W / 2, y, text)
    else:
        c.drawString(x, y, text)

def body(c, x, y, text, size=16, color=BODY_TEXT, centered=False):
    c.setFillColor(color)
    c.setFont("Helvetica", size)
    if centered:
        c.drawCentredString(PAGE_W / 2, y, text)
    else:
        c.drawString(x, y, text)

def draw_orbital_ring(c, cx, cy, rx, ry, angle_deg=0, alpha=0.12):
    """Draw an elliptical ring to evoke the Dalaxi logo orbit."""
    c.saveState()
    c.translate(cx, cy)
    c.rotate(angle_deg)
    c.setStrokeColor(Color(0.60, 0.38, 0.93, alpha=alpha))
    c.setLineWidth(1.2)
    c.ellipse(-rx, -ry, rx, ry, fill=0, stroke=1)
    c.restoreState()

def draw_data_nodes(c, cx, cy, radius, count=8, alpha=0.15):
    """Draw small dots in a circle pattern — data/constellation motif."""
    for i in range(count):
        angle = 2 * math.pi * i / count
        nx = cx + radius * math.cos(angle)
        ny = cy + radius * math.sin(angle)
        c.setFillColor(Color(0.62, 0.48, 0.92, alpha=alpha))
        c.circle(nx, ny, 3, fill=1, stroke=0)
        # Faint connecting line to center
        c.setStrokeColor(Color(0.62, 0.48, 0.92, alpha=alpha * 0.4))
        c.setLineWidth(0.4)
        c.line(cx, cy, nx, ny)


# ══════════════════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════════════════
def create():
    c = canvas.Canvas(
        "E:/Dalaxi/Claudie-web/dalaxi-website/Dalaxi-Homepage-V3.pdf",
        pagesize=(PAGE_W, PAGE_H))

    bg(c)  # full dark background

    Y = PAGE_H  # running y-cursor (top-down)

    # ─────────────────────────────────────────────────────
    #  NAVIGATION BAR  (floating glass, pill shape)
    # ─────────────────────────────────────────────────────
    NAV_H = 60
    Y -= 30  # top margin
    nav_y = Y - NAV_H
    glass_card(c, 50, nav_y, PAGE_W - 100, NAV_H, 30, 0.15, 0.45)

    # Logo text
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 26)
    c.drawString(90, nav_y + 18, "DALAXI")
    # Orbital dot accent (brand logo nod)
    c.setFillColor(ACCENT_LIGHT)
    c.circle(189, nav_y + 28, 4, fill=1, stroke=0)

    # Nav links
    nav_links = ["Solutions", "Industries", "Technology", "Case Studies", "About", "Careers"]
    nx = 420
    c.setFont("Helvetica", 13)
    for link in nav_links:
        c.setFillColor(Color(1, 1, 1, alpha=0.65))
        c.drawString(nx, nav_y + 20, link)
        nx += 115

    # CTA
    cta_button(c, PAGE_W - 180, nav_y + NAV_H / 2, "Get Started", 140, 40, primary=True)

    Y = nav_y - 20

    # ─────────────────────────────────────────────────────
    #  HERO SECTION
    # ─────────────────────────────────────────────────────
    HERO_H = 820
    hero_top = Y
    hero_bot = Y - HERO_H

    # Cosmic background layers
    nebula(c, 1100, hero_bot + 500, 200, DEEP_PURPLE, 12)
    nebula(c, 250, hero_bot + 250, 160, ELECTRIC_BLUE, 10)
    nebula(c, 720, hero_bot + 700, 100, ACCENT_MID, 8)
    stars(c, 0, hero_bot, PAGE_W, HERO_H, 180)
    grid_overlay(c, 0, hero_bot, PAGE_W, HERO_H)

    # Orbital rings — galaxy motif from logo
    draw_orbital_ring(c, 1050, hero_bot + 420, 280, 120, -20, 0.08)
    draw_orbital_ring(c, 1050, hero_bot + 420, 340, 150, 10, 0.05)
    draw_data_nodes(c, 1050, hero_bot + 420, 200, 10, 0.12)

    # Badge
    pill_badge(c, PAGE_W / 2, hero_top - 100, "\u2726  AI-Powered Enterprise Solutions  \u2726", 340)

    # Headline — two lines
    heading(c, 0, hero_top - 200, "Simplifying Complexity.", 64, WHITE, centered=True)
    heading(c, 0, hero_top - 275, "Scaling Intelligence.", 64, ACCENT_LIGHT, centered=True)

    # Subheadline
    body(c, 0, hero_top - 340,
         "We architect enterprise-grade AI ecosystems that transform your data",
         18, BODY_TEXT, centered=True)
    body(c, 0, hero_top - 366,
         "into intelligent, scalable solutions \u2014 from strategy to deployment.",
         18, BODY_TEXT, centered=True)

    # Two CTA buttons
    btn_y = hero_top - 440
    cta_button(c, PAGE_W / 2 - 135, btn_y, "Start Your Project", 240, 54, primary=True)
    cta_button(c, PAGE_W / 2 + 145, btn_y, "Explore Solutions \u2192", 240, 54, primary=False)

    # Scroll hint
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 10)
    c.drawCentredString(PAGE_W / 2, hero_bot + 50, "SCROLL TO EXPLORE")
    c.setStrokeColor(MUTED)
    c.setLineWidth(0.8)
    c.line(PAGE_W / 2, hero_bot + 42, PAGE_W / 2, hero_bot + 18)

    Y = hero_bot

    # ─────────────────────────────────────────────────────
    #  STATS BAR  (floating glass strip)
    # ─────────────────────────────────────────────────────
    STATS_H = 110
    Y -= 10
    stats_y = Y - STATS_H
    glass_card(c, 80, stats_y, PAGE_W - 160, STATS_H, 24, 0.15, 0.50)

    stats_data = [
        ("150+", "Enterprise Clients"),
        ("$2B+", "Revenue Impact"),
        ("98%", "Client Retention"),
        ("15+", "Countries Served"),
        ("500+", "Projects Delivered"),
    ]
    s_spacing = (PAGE_W - 160) / len(stats_data)
    for i, (val, lbl) in enumerate(stats_data):
        sx = 80 + s_spacing * i + s_spacing / 2
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 34)
        c.drawCentredString(sx, stats_y + 60, val)
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 12)
        c.drawCentredString(sx, stats_y + 30, lbl)
        if i < len(stats_data) - 1:
            dx = 80 + s_spacing * (i + 1)
            c.setStrokeColor(FAINT)
            c.setLineWidth(1)
            c.line(dx, stats_y + 20, dx, stats_y + STATS_H - 20)

    Y = stats_y - 30

    # ─────────────────────────────────────────────────────
    #  TRUSTED BY (logo strip)
    # ─────────────────────────────────────────────────────
    TRUST_H = 90
    trust_y = Y - TRUST_H

    c.setFillColor(MUTED)
    c.setFont("Helvetica", 11)
    c.drawCentredString(PAGE_W / 2, trust_y + TRUST_H - 10, "TRUSTED BY INDUSTRY LEADERS")

    logos = ["Microsoft", "AWS", "Google Cloud", "Unilever", "HBL", "Jazz", "Engro", "Nestl\u00e9"]
    l_spacing = (PAGE_W - 200) / len(logos)
    for i, name in enumerate(logos):
        lx = 100 + l_spacing * i + l_spacing / 2
        c.setFillColor(Color(1, 1, 1, alpha=0.20))
        c.setFont("Helvetica-Bold", 15)
        c.drawCentredString(lx, trust_y + 18, name)

    Y = trust_y - 10
    glow_line(c, 100, Y, PAGE_W - 100, Y, DEEP_PURPLE)
    Y -= 20

    # ─────────────────────────────────────────────────────
    #  SERVICES SECTION — 6 glass cards, 3×2 grid
    # ─────────────────────────────────────────────────────
    SVC_H = 1320
    svc_top = Y
    svc_bot = Y - SVC_H

    # Ambient
    nebula(c, 150, svc_bot + 700, 180, ELECTRIC_BLUE, 8)
    nebula(c, 1300, svc_bot + 900, 140, DEEP_PURPLE, 7)
    stars(c, 0, svc_bot, PAGE_W, SVC_H, 50)

    section_label_centered(c, svc_top - 50, "/ /  S E R V I C E S")
    heading(c, 0, svc_top - 110, "What We Build", 50, WHITE, centered=True)
    body(c, 0, svc_top - 150,
         "End-to-end enterprise solutions from custom software to AI-driven automation",
         17, BODY_TEXT, centered=True)

    services = [
        {
            "icon": "\u2699",  # gear
            "title": "Enterprise Software\nDevelopment",
            "desc": "Custom ERP systems, data management\nplatforms, CRM solutions, and cloud-\nnative applications built for scale.",
            "tags": ["ERP", "SaaS", "Cloud", "APIs"],
            "color": DEEP_PURPLE,
        },
        {
            "icon": "\u27E8/\u27E9",  # code brackets
            "title": "Web & Application\nEngineering",
            "desc": "High-performance websites, progressive\nweb apps, e-commerce platforms, and\nmicroservices architectures.",
            "tags": ["React", "Next.js", "Node", "AWS"],
            "color": ELECTRIC_BLUE,
        },
        {
            "icon": "\u25C8",  # diamond
            "title": "AI & Intelligent\nAutomation",
            "desc": "Machine learning models, NLP pipelines,\ncomputer vision, RPA, and generative\nAI integration for operations.",
            "tags": ["ML/AI", "RPA", "NLP", "GenAI"],
            "color": ACCENT_MID,
        },
        {
            "icon": "\u25EF",  # large circle
            "title": "Digital Experience\n& CX Design",
            "desc": "User research, UX/UI design, customer\njourney orchestration, and design\nsystems that drive conversions.",
            "tags": ["UX/UI", "CX", "Figma", "Design"],
            "color": DEEP_PURPLE,
        },
        {
            "icon": "\u25B6",  # play
            "title": "Programmatic\nAdvertising & MarTech",
            "desc": "AI-optimized programmatic campaigns,\nreal-time bidding, attribution modeling,\nand marketing automation at scale.",
            "tags": ["DSP", "RTB", "DMP", "CDP"],
            "color": ELECTRIC_BLUE,
        },
        {
            "icon": "\u2191",  # up arrow
            "title": "Advanced Technical\nSEO & Growth",
            "desc": "Enterprise technical SEO, schema\narchitecture, Core Web Vitals, and\ndata-driven growth analytics.",
            "tags": ["SEO", "Schema", "GA4", "CRO"],
            "color": ACCENT_MID,
        },
    ]

    card_w = 400
    card_h = 340
    gap_x = 40
    gap_y = 40
    grid_w = 3 * card_w + 2 * gap_x
    start_x = (PAGE_W - grid_w) / 2
    row_start_y = svc_top - 200

    for idx, svc in enumerate(services):
        col = idx % 3
        row = idx // 3
        cx = start_x + col * (card_w + gap_x)
        cy = row_start_y - row * (card_h + gap_y) - card_h

        # Subtle glow behind card
        nebula(c, cx + card_w / 2, cy + card_h / 2, 60, svc["color"], 4)

        glass_card(c, cx, cy, card_w, card_h, 18, 0.18, 0.55)

        # Top accent line
        c.setFillColor(Color(svc["color"].red, svc["color"].green, svc["color"].blue, alpha=0.6))
        c.roundRect(cx + card_w / 2 - 50, cy + card_h - 1.5, 100, 2, 1, fill=1, stroke=0)

        # Icon in circle
        icon_r = 26
        icon_cx = cx + 40
        icon_cy = cy + card_h - 50
        c.setFillColor(Color(svc["color"].red, svc["color"].green, svc["color"].blue, alpha=0.2))
        c.circle(icon_cx, icon_cy, icon_r, fill=1, stroke=0)
        c.setStrokeColor(Color(svc["color"].red, svc["color"].green, svc["color"].blue, alpha=0.4))
        c.setLineWidth(0.8)
        c.circle(icon_cx, icon_cy, icon_r, fill=0, stroke=1)
        c.setFillColor(ACCENT_LIGHT)
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(icon_cx, icon_cy - 6, svc["icon"])

        # Title
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 21)
        for i, line in enumerate(svc["title"].split("\n")):
            c.drawString(cx + 30, cy + card_h - 100 - i * 27, line)

        # Description
        c.setFillColor(BODY_TEXT)
        c.setFont("Helvetica", 13)
        for i, line in enumerate(svc["desc"].split("\n")):
            c.drawString(cx + 30, cy + card_h - 170 - i * 19, line)

        # Tags
        tx = cx + 30
        for tag in svc["tags"]:
            tw = len(tag) * 7.5 + 20
            c.setFillColor(Color(0.21, 0.09, 0.48, alpha=0.3))
            c.roundRect(tx, cy + 22, tw, 28, 14, fill=1, stroke=0)
            c.setStrokeColor(Color(0.50, 0.30, 0.90, alpha=0.25))
            c.setLineWidth(0.5)
            c.roundRect(tx, cy + 22, tw, 28, 14, fill=0, stroke=1)
            c.setFillColor(HexColor("#c4b5fd"))
            c.setFont("Helvetica", 10.5)
            c.drawCentredString(tx + tw / 2, cy + 30, tag)
            tx += tw + 10

    Y = svc_bot
    glow_line(c, 100, Y, PAGE_W - 100, Y, DEEP_PURPLE)

    # ─────────────────────────────────────────────────────
    #  WHY DALAXI — Split layout: left text + right glass panel
    # ─────────────────────────────────────────────────────
    WHY_H = 900
    Y -= 20
    why_top = Y
    why_bot = Y - WHY_H

    nebula(c, 1050, why_bot + 500, 220, DEEP_PURPLE, 10)
    nebula(c, 1100, why_bot + 300, 120, ELECTRIC_BLUE, 7)
    draw_orbital_ring(c, 1050, why_bot + 420, 200, 90, -15, 0.06)
    draw_orbital_ring(c, 1050, why_bot + 420, 260, 110, 12, 0.04)
    stars(c, 700, why_bot, 740, WHY_H, 35)

    section_label(c, 100, why_top - 60, "/ /  W H Y   D A L A X I")
    heading(c, 100, why_top - 125, "The Enterprise", 52)
    heading(c, 100, why_top - 185, "Edge.", 52, ACCENT_LIGHT)

    body(c, 100, why_top - 240,
         "We don\u2019t just build software \u2014 we architect competitive", 17)
    body(c, 100, why_top - 265,
         "advantage through intelligent systems designed for", 17)
    body(c, 100, why_top - 290,
         "your industry.", 17)

    # Differentiators
    diffs = [
        ("01", "Industry-Specific Expertise",
         "Deep domain knowledge in BFSI, healthcare,\nretail, manufacturing, and telecom."),
        ("02", "AI-First Architecture",
         "Every solution leverages machine learning for\nsmarter automation and predictive insights."),
        ("03", "End-to-End Delivery",
         "Strategy to deployment to managed services \u2014\none partner for complete transformation."),
        ("04", "Enterprise-Grade Security",
         "SOC 2 compliant, zero-trust architecture,\nfull data sovereignty and governance."),
    ]

    dy = why_top - 370
    for num, title, desc in diffs:
        # Neon number
        c.setFillColor(Color(ACCENT_LIGHT.red, ACCENT_LIGHT.green, ACCENT_LIGHT.blue, alpha=0.8))
        c.setFont("Helvetica-Bold", 26)
        c.drawString(100, dy, num)

        # Connecting dot
        c.setFillColor(ACCENT_LIGHT)
        c.circle(143, dy + 9, 3.5, fill=1, stroke=0)

        # Title
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 19)
        c.drawString(165, dy, title)

        # Desc
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 12.5)
        for i, line in enumerate(desc.split("\n")):
            c.drawString(165, dy - 24 - i * 17, line)

        dy -= 120

    # Right side — Glass metrics card
    panel_x = 740
    panel_w = 580
    panel_h = 520
    panel_y = why_top - 150 - panel_h
    glass_card(c, panel_x, panel_y, panel_w, panel_h, 22, 0.20, 0.50)

    # Title inside panel
    c.setFillColor(MUTED)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(panel_x + 40, panel_y + panel_h - 40, "PERFORMANCE METRICS")

    metrics = [
        ("99.9%", "Uptime SLA Guarantee", ACCENT_LIGHT),
        ("40%", "Avg Cost Reduction", HexColor("#60a5fa")),
        ("3\u00d7", "Faster Time-to-Market", ACCENT_LIGHT),
        ("24/7", "Dedicated Support & SRE", HexColor("#60a5fa")),
    ]
    my = panel_y + panel_h - 90
    for val, lbl, accent in metrics:
        c.setFillColor(accent)
        c.setFont("Helvetica-Bold", 42)
        c.drawString(panel_x + 40, my, val)

        c.setFillColor(Color(1, 1, 1, alpha=0.45))
        c.setFont("Helvetica", 14)
        c.drawString(panel_x + 40, my - 28, lbl)

        # Divider
        c.setStrokeColor(FAINT)
        c.setLineWidth(0.8)
        c.line(panel_x + 40, my - 48, panel_x + panel_w - 40, my - 48)

        my -= 110

    Y = why_bot
    glow_line(c, 100, Y, PAGE_W - 100, Y, DEEP_PURPLE)

    # ─────────────────────────────────────────────────────
    #  INDUSTRIES — 6 tall vertical cards
    # ─────────────────────────────────────────────────────
    IND_H = 750
    Y -= 20
    ind_top = Y
    ind_bot = Y - IND_H

    nebula(c, 720, ind_bot + 300, 200, DEEP_PURPLE, 6)
    stars(c, 0, ind_bot, PAGE_W, IND_H, 30)

    section_label_centered(c, ind_top - 50, "/ /  I N D U S T R I E S")
    heading(c, 0, ind_top - 115, "Sectors We Transform", 50, WHITE, centered=True)
    body(c, 0, ind_top - 155,
         "Deep vertical expertise delivering measurable impact across regulated industries",
         17, BODY_TEXT, centered=True)

    industries = [
        ("\u2666", "Banking &\nFinance", "Digital banking, fintech\nplatforms, fraud detection,\nregulatory compliance"),
        ("\u2695", "Healthcare\n& Life Sciences", "EMR/EHR, telemedicine,\nclinical AI, HIPAA-\ncompliant platforms"),
        ("\u25CF", "Retail &\nE-Commerce", "Omnichannel, AI-powered\ninventory, personalization\nengines, loyalty systems"),
        ("\u2692", "Manufacturing\n& Supply Chain", "Smart factory, IIoT,\npredictive maintenance,\nsupply chain AI"),
        ("\u25B2", "Telecom\n& Media", "Network optimization,\nOTT platforms, subscriber\nanalytics, 5G solutions"),
        ("\u26A1", "Energy &\nUtilities", "Smart grid management,\nrenewable optimization,\nasset intelligence"),
    ]

    i_card_w = 195
    i_card_h = 320
    i_gap = 18
    i_grid_w = 6 * i_card_w + 5 * i_gap
    i_start_x = (PAGE_W - i_grid_w) / 2
    i_base_y = ind_top - 210

    for idx, (icon, title, desc) in enumerate(industries):
        ix = i_start_x + idx * (i_card_w + i_gap)
        iy = i_base_y - i_card_h

        glass_card(c, ix, iy, i_card_w, i_card_h, 14, 0.15, 0.50)

        # Icon
        c.setFillColor(Color(DEEP_PURPLE.red, DEEP_PURPLE.green, DEEP_PURPLE.blue, alpha=0.25))
        c.circle(ix + i_card_w / 2, iy + i_card_h - 50, 28, fill=1, stroke=0)
        c.setFillColor(ACCENT_LIGHT)
        c.setFont("Helvetica-Bold", 22)
        c.drawCentredString(ix + i_card_w / 2, iy + i_card_h - 57, icon)

        # Title
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 15.5)
        for i, tl in enumerate(title.split("\n")):
            c.drawCentredString(ix + i_card_w / 2, iy + i_card_h - 105 - i * 20, tl)

        # Desc
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 11)
        for i, dl in enumerate(desc.split("\n")):
            c.drawCentredString(ix + i_card_w / 2, iy + i_card_h - 165 - i * 16, dl)

        # Learn more link
        c.setFillColor(ACCENT_LIGHT)
        c.setFont("Helvetica-Bold", 11)
        c.drawCentredString(ix + i_card_w / 2, iy + 25, "Learn More \u2192")

    Y = ind_bot
    glow_line(c, 100, Y, PAGE_W - 100, Y, DEEP_PURPLE)

    # ─────────────────────────────────────────────────────
    #  THE DALAXI FRAMEWORK — 4 phase process
    # ─────────────────────────────────────────────────────
    FW_H = 700
    Y -= 20
    fw_top = Y
    fw_bot = Y - FW_H

    nebula(c, PAGE_W / 2, fw_bot + 350, 250, DEEP_PURPLE, 8)
    stars(c, 0, fw_bot, PAGE_W, FW_H, 25)

    section_label_centered(c, fw_top - 50, "/ /  O U R   F R A M E W O R K")
    heading(c, 0, fw_top - 115, "The Dalaxi Method\u2122", 50, WHITE, centered=True)
    body(c, 0, fw_top - 155,
         "A proven 4-phase methodology that ensures predictable, scalable outcomes",
         17, BODY_TEXT, centered=True)

    phases = [
        ("DISCOVER", "Deep-dive analysis of your\nbusiness processes, pain\npoints, and tech landscape"),
        ("ARCHITECT", "Solution design with security-\nfirst principles and scalable\nintegration strategy"),
        ("ENGINEER", "Agile development with CI/CD\npipelines, automated testing,\nand quality gates"),
        ("EVOLVE", "AI-driven monitoring, continuous\noptimization, and managed\nservices partnership"),
    ]

    ph_w = 280
    ph_h = 340
    ph_gap = 40
    ph_grid_w = 4 * ph_w + 3 * ph_gap
    ph_start_x = (PAGE_W - ph_grid_w) / 2
    ph_base_y = fw_top - 210

    for idx, (title, desc) in enumerate(phases):
        px = ph_start_x + idx * (ph_w + ph_gap)
        py = ph_base_y - ph_h

        glass_card(c, px, py, ph_w, ph_h, 18, 0.18, 0.50)

        # Phase number circle
        nc = px + ph_w / 2
        ncy = py + ph_h - 60
        c.setFillColor(Color(DEEP_PURPLE.red, DEEP_PURPLE.green, DEEP_PURPLE.blue, alpha=0.35))
        c.circle(nc, ncy, 36, fill=1, stroke=0)
        c.setStrokeColor(Color(ACCENT_LIGHT.red, ACCENT_LIGHT.green, ACCENT_LIGHT.blue, alpha=0.4))
        c.setLineWidth(1)
        c.circle(nc, ncy, 36, fill=0, stroke=1)
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 24)
        c.drawCentredString(nc, ncy - 8, str(idx + 1))

        # Title
        c.setFillColor(ACCENT_LIGHT)
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(px + ph_w / 2, py + ph_h - 120, title)

        # Desc
        c.setFillColor(BODY_TEXT)
        c.setFont("Helvetica", 12.5)
        for i, dl in enumerate(desc.split("\n")):
            c.drawCentredString(px + ph_w / 2, py + ph_h - 155 - i * 18, dl)

        # Connection arrow
        if idx < 3:
            ax = px + ph_w + 5
            c.setFillColor(Color(ACCENT_LIGHT.red, ACCENT_LIGHT.green, ACCENT_LIGHT.blue, alpha=0.35))
            c.setFont("Helvetica-Bold", 22)
            c.drawCentredString(ax + ph_gap / 2, ncy - 3, "\u2192")

    Y = fw_bot
    glow_line(c, 100, Y, PAGE_W - 100, Y, DEEP_PURPLE)

    # ─────────────────────────────────────────────────────
    #  CASE STUDY — Full-width testimonial card
    # ─────────────────────────────────────────────────────
    CS_H = 620
    Y -= 20
    cs_top = Y
    cs_bot = Y - CS_H

    nebula(c, 250, cs_bot + 350, 180, ELECTRIC_BLUE, 8)
    nebula(c, 1200, cs_bot + 250, 140, DEEP_PURPLE, 7)
    stars(c, 0, cs_bot, PAGE_W, CS_H, 30)

    section_label_centered(c, cs_top - 50, "/ /  C A S E   S T U D Y")
    heading(c, 0, cs_top - 110, "Real Results. Real Impact.", 46, WHITE, centered=True)

    # Large glass card
    cs_card_h = 380
    cs_card_y = cs_top - 160 - cs_card_h
    glass_card(c, 100, cs_card_y, PAGE_W - 200, cs_card_h, 22, 0.20, 0.50)

    # Client badge
    pill_badge(c, PAGE_W / 2, cs_card_y + cs_card_h - 35, "FORTUNE 500 FINANCIAL SERVICES CLIENT", 400)

    # Metrics row
    cs_metrics = [
        ("60%", "Cost Reduction"),
        ("3\u00d7", "Processing Speed"),
        ("$50M+", "Annual Revenue Impact"),
        ("99.99%", "System Uptime"),
    ]
    cm_spacing = (PAGE_W - 200) / 4
    for i, (val, lbl) in enumerate(cs_metrics):
        mx = 100 + cm_spacing * i + cm_spacing / 2
        c.setFillColor(ACCENT_LIGHT)
        c.setFont("Helvetica-Bold", 48)
        c.drawCentredString(mx, cs_card_y + cs_card_h - 110, val)
        c.setFillColor(MUTED)
        c.setFont("Helvetica", 13)
        c.drawCentredString(mx, cs_card_y + cs_card_h - 140, lbl)

    # Quote
    c.setFillColor(Color(1, 1, 1, alpha=0.75))
    c.setFont("Helvetica-Oblique", 17)
    c.drawCentredString(PAGE_W / 2, cs_card_y + 110,
                        "\u201CDalaxi became a strategic technology partner that fundamentally")
    c.drawCentredString(PAGE_W / 2, cs_card_y + 86,
                        "changed how we operate, compete, and serve our customers.\u201D")

    c.setFillColor(MUTED)
    c.setFont("Helvetica", 13)
    c.drawCentredString(PAGE_W / 2, cs_card_y + 50,
                        "\u2014 Chief Technology Officer, Fortune 500 Enterprise Client")

    # View all
    c.setFillColor(ACCENT_LIGHT)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(PAGE_W / 2, cs_card_y + 15, "View All Case Studies  \u2192")

    Y = cs_bot

    # ─────────────────────────────────────────────────────
    #  TECHNOLOGY PARTNERS
    # ─────────────────────────────────────────────────────
    TECH_H = 300
    Y -= 10
    tech_top = Y
    tech_bot = Y - TECH_H

    section_label_centered(c, tech_top - 50, "/ /  T E C H   P A R T N E R S")
    heading(c, 0, tech_top - 110, "Built on World-Class Technology", 42, WHITE, centered=True)
    body(c, 0, tech_top - 150,
         "We partner with global technology leaders to deliver enterprise solutions",
         16, BODY_TEXT, centered=True)

    partners = ["Microsoft Azure", "AWS", "Google Cloud", "Salesforce", "SAP", "Oracle", "OpenAI", "Snowflake"]
    p_spacing = (PAGE_W - 200) / len(partners)
    for i, p in enumerate(partners):
        px = 100 + p_spacing * i + p_spacing / 2
        pw = len(p) * 9 + 36
        glass_card(c, px - pw / 2, tech_bot + 40, pw, 48, 24, 0.15, 0.45)
        c.setFillColor(Color(1, 1, 1, alpha=0.55))
        c.setFont("Helvetica-Bold", 12)
        c.drawCentredString(px, tech_bot + 58, p)

    Y = tech_bot
    glow_line(c, 100, Y, PAGE_W - 100, Y, DEEP_PURPLE)

    # ─────────────────────────────────────────────────────
    #  CTA SECTION
    # ─────────────────────────────────────────────────────
    CTA_H = 500
    Y -= 10
    cta_top = Y
    cta_bot = Y - CTA_H

    # Big cosmic glow
    nebula(c, PAGE_W / 2, cta_bot + CTA_H / 2, 350, DEEP_PURPLE, 14)
    nebula(c, PAGE_W / 2, cta_bot + CTA_H / 2, 200, ELECTRIC_BLUE, 8)
    draw_orbital_ring(c, PAGE_W / 2, cta_bot + CTA_H / 2, 300, 130, -10, 0.06)
    draw_orbital_ring(c, PAGE_W / 2, cta_bot + CTA_H / 2, 380, 170, 15, 0.04)
    stars(c, 200, cta_bot, PAGE_W - 400, CTA_H, 60)

    heading(c, 0, cta_top - 140, "Ready to Build the", 54, WHITE, centered=True)
    heading(c, 0, cta_top - 205, "Future?", 54, ACCENT_LIGHT, centered=True)

    body(c, 0, cta_top - 260,
         "Let\u2019s discuss how Dalaxi can architect the intelligent systems", 18, BODY_TEXT, centered=True)
    body(c, 0, cta_top - 288,
         "your enterprise needs to lead in the AI era.", 18, BODY_TEXT, centered=True)

    btn_cta_y = cta_top - 370
    cta_button(c, PAGE_W / 2 - 140, btn_cta_y, "Get Free Assessment", 250, 56, primary=True)
    cta_button(c, PAGE_W / 2 + 145, btn_cta_y, "Schedule a Call \u2192", 250, 56, primary=False)

    Y = cta_bot

    # ─────────────────────────────────────────────────────
    #  FOOTER
    # ─────────────────────────────────────────────────────
    FOOT_H = 420
    Y -= 10
    ft_top = Y
    ft_bot = Y - FOOT_H

    glow_line(c, 80, ft_top, PAGE_W - 80, ft_top, DEEP_PURPLE)

    # Logo
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 30)
    c.drawString(100, ft_top - 55, "DALAXI")
    c.setFillColor(ACCENT_LIGHT)
    c.circle(201, ft_top - 45, 4, fill=1, stroke=0)

    # Tagline
    c.setFillColor(MUTED)
    c.setFont("Helvetica", 14)
    c.drawString(100, ft_top - 85, "Simplifying Complexity. Scaling Intelligence.")

    # Social icons placeholder
    socials = ["\u25CF LI", "\u25CF X", "\u25CF GH", "\u25CF YT"]
    sox = 100
    for s in socials:
        c.setFillColor(Color(1, 1, 1, alpha=0.3))
        c.setFont("Helvetica", 11)
        c.drawString(sox, ft_top - 115, s)
        sox += 60

    # Footer columns
    footer_cols = [
        ("Solutions", ["Enterprise Software", "Web Engineering", "AI & Automation",
                       "Digital CX Design", "Programmatic Ads", "Technical SEO"]),
        ("Industries", ["Banking & Finance", "Healthcare", "Retail & Commerce",
                        "Manufacturing", "Telecom & Media", "Energy & Utilities"]),
        ("Company", ["About Dalaxi", "Leadership Team", "Careers",
                     "Case Studies", "Blog & Insights", "Contact Us"]),
        ("Connect", ["info@dalaxi.com", "+92-XXX-XXXXXXX", "Lahore, Pakistan",
                     "Dubai, UAE (Coming)", "LinkedIn", "GitHub"]),
    ]

    col_x = 480
    for title, items in footer_cols:
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 14)
        c.drawString(col_x, ft_top - 50, title)

        iy = ft_top - 80
        for item in items:
            c.setFillColor(Color(1, 1, 1, alpha=0.35))
            c.setFont("Helvetica", 12)
            c.drawString(col_x, iy, item)
            iy -= 25
        col_x += 220

    # Bottom bar
    c.setStrokeColor(FAINT)
    c.setLineWidth(0.8)
    c.line(80, ft_bot + 55, PAGE_W - 80, ft_bot + 55)

    c.setFillColor(Color(1, 1, 1, alpha=0.25))
    c.setFont("Helvetica", 11)
    c.drawString(100, ft_bot + 28, "\u00a9 2024\u20132026 Dalaxi (Private) Limited. All rights reserved.")
    c.drawRightString(PAGE_W - 100, ft_bot + 28,
                      "Privacy Policy  |  Terms of Service  |  Cookie Settings")

    # ─── Save ────────────────────────────────────────────
    c.save()
    print("Dalaxi Homepage V3 Mockup saved successfully!")

if __name__ == "__main__":
    create()
