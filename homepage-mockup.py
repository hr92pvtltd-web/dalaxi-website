"""
Dalaxi.com Homepage Visual Mockup
Brand Colors: #36187A (Primary Purple), #090909 (Black), #ffffff (White), #1b05bc (Electric Blue)
Fonts: Azonix Bold (headings), Poppins (body)
"""

from reportlab.lib.pagesizes import A3
from reportlab.lib.units import inch, mm
from reportlab.lib.colors import HexColor, white, Color
from reportlab.pdfgen import canvas
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

# Brand colors
PURPLE = HexColor("#36187A")
BLACK = HexColor("#090909")
WHITE = HexColor("#ffffff")
BLUE = HexColor("#1b05bc")
DARK_PURPLE = HexColor("#1a0a3e")
LIGHT_PURPLE = HexColor("#4a2090")
GREY_BG = HexColor("#f8f9fa")
GREY_TEXT = HexColor("#6b7280")
ACCENT_GRADIENT_START = HexColor("#36187A")
ACCENT_GRADIENT_END = HexColor("#1b05bc")

# Page setup - using a tall custom page for full homepage mockup
PAGE_WIDTH = 1200
PAGE_HEIGHT = 6800  # Tall page for full homepage

def draw_gradient_rect(c, x, y, w, h, color1, color2, steps=50):
    """Draw a vertical gradient rectangle."""
    step_h = h / steps
    for i in range(steps):
        r = color1.red + (color2.red - color1.red) * i / steps
        g = color1.green + (color2.green - color1.green) * i / steps
        b = color1.blue + (color2.blue - color1.blue) * i / steps
        c.setFillColor(Color(r, g, b))
        c.rect(x, y + h - (i + 1) * step_h, w, step_h + 1, fill=1, stroke=0)

def draw_rounded_rect(c, x, y, w, h, radius=10):
    """Draw a rounded rectangle path."""
    c.roundRect(x, y, w, h, radius, fill=1, stroke=0)

def create_mockup():
    c = canvas.Canvas("E:/Dalaxi/Claudie-web/dalaxi-website/Dalaxi-Homepage-Mockup.pdf",
                       pagesize=(PAGE_WIDTH, PAGE_HEIGHT))

    current_y = PAGE_HEIGHT

    # =========================================================
    # SECTION 1: NAVIGATION BAR
    # =========================================================
    nav_height = 80
    current_y -= nav_height
    c.setFillColor(BLACK)
    c.rect(0, current_y, PAGE_WIDTH, nav_height, fill=1, stroke=0)

    # Logo
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 28)
    c.drawString(60, current_y + 28, "DALAXI")

    # Nav links
    c.setFont("Helvetica", 14)
    nav_items = ["Solutions", "Industries", "Technology", "Case Studies", "About", "Careers"]
    nav_x = 400
    for item in nav_items:
        c.drawString(nav_x, current_y + 32, item)
        nav_x += 110

    # CTA button
    c.setFillColor(PURPLE)
    draw_rounded_rect(c, 1040, current_y + 18, 120, 42, 6)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 13)
    c.drawString(1058, current_y + 33, "Contact Us")

    # =========================================================
    # SECTION 2: HERO SECTION
    # =========================================================
    hero_height = 700
    current_y -= hero_height
    draw_gradient_rect(c, 0, current_y, PAGE_WIDTH, hero_height, DARK_PURPLE, PURPLE)

    # Decorative grid lines (galaxy/data aesthetic)
    c.setStrokeColor(Color(1, 1, 1, alpha=0.05))
    c.setLineWidth(0.5)
    for i in range(0, PAGE_WIDTH, 60):
        c.line(i, current_y, i, current_y + hero_height)
    for i in range(0, hero_height, 60):
        c.line(0, current_y + i, PAGE_WIDTH, current_y + i)

    # Decorative circles (galaxy dots)
    c.setFillColor(Color(1, 1, 1, alpha=0.08))
    c.circle(900, current_y + 500, 200, fill=1, stroke=0)
    c.circle(1050, current_y + 350, 120, fill=1, stroke=0)
    c.setFillColor(Color(0.1, 0.02, 0.74, alpha=0.3))
    c.circle(150, current_y + 200, 180, fill=1, stroke=0)

    # Hero text
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(80, current_y + hero_height - 180, "ENTERPRISE AI SOLUTIONS")

    # Accent line
    c.setFillColor(BLUE)
    c.rect(80, current_y + hero_height - 195, 60, 3, fill=1, stroke=0)

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 52)
    c.drawString(80, current_y + hero_height - 260, "Simplifying Complexity.")
    c.setFont("Helvetica-Bold", 52)
    c.drawString(80, current_y + hero_height - 320, "Transforming Data Into")
    c.setFillColor(HexColor("#a78bfa"))
    c.drawString(80, current_y + hero_height - 380, "Intelligent Solutions.")

    c.setFillColor(Color(1, 1, 1, alpha=0.8))
    c.setFont("Helvetica", 17)
    c.drawString(80, current_y + hero_height - 430,
                 "We architect enterprise-grade digital ecosystems that drive growth,")
    c.drawString(80, current_y + hero_height - 455,
                 "operational excellence, and competitive advantage for global businesses.")

    # CTA Buttons
    c.setFillColor(BLUE)
    draw_rounded_rect(c, 80, current_y + hero_height - 530, 220, 50, 8)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(110, current_y + hero_height - 512, "Schedule a Consultation")

    c.setStrokeColor(WHITE)
    c.setLineWidth(1.5)
    c.setFillColor(Color(0, 0, 0, alpha=0))
    c.roundRect(320, current_y + hero_height - 530, 180, 50, 8, fill=0, stroke=1)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 15)
    c.drawString(355, current_y + hero_height - 512, "Explore Solutions")

    # Stats bar at bottom of hero
    stats_bar_height = 100
    c.setFillColor(Color(0, 0, 0, alpha=0.3))
    c.rect(0, current_y, PAGE_WIDTH, stats_bar_height, fill=1, stroke=0)

    stats = [
        ("150+", "Enterprise Clients"),
        ("$2B+", "Revenue Generated"),
        ("98%", "Client Retention"),
        ("15+", "Countries Served"),
    ]
    stat_x = 80
    for val, label in stats:
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 36)
        c.drawString(stat_x, current_y + 50, val)
        c.setFillColor(Color(1, 1, 1, alpha=0.6))
        c.setFont("Helvetica", 13)
        c.drawString(stat_x, current_y + 25, label)
        stat_x += 280

    # =========================================================
    # SECTION 3: TRUSTED BY / LOGOS BAR
    # =========================================================
    logos_height = 120
    current_y -= logos_height
    c.setFillColor(WHITE)
    c.rect(0, current_y, PAGE_WIDTH, logos_height, fill=1, stroke=0)

    c.setFillColor(GREY_TEXT)
    c.setFont("Helvetica", 13)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + logos_height - 30, "TRUSTED BY INDUSTRY LEADERS")

    # Placeholder logo boxes
    logo_x = 120
    for i in range(6):
        c.setFillColor(HexColor("#e5e7eb"))
        draw_rounded_rect(c, logo_x, current_y + 20, 130, 45, 6)
        c.setFillColor(GREY_TEXT)
        c.setFont("Helvetica", 11)
        c.drawCentredString(logo_x + 65, current_y + 37, f"Client Logo {i+1}")
        logo_x += 165

    # =========================================================
    # SECTION 4: CORE SERVICES
    # =========================================================
    services_height = 1100
    current_y -= services_height
    c.setFillColor(GREY_BG)
    c.rect(0, current_y, PAGE_WIDTH, services_height, fill=1, stroke=0)

    # Section header
    c.setFillColor(PURPLE)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + services_height - 60, "WHAT WE DO")

    c.setFillColor(BLACK)
    c.setFont("Helvetica-Bold", 40)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + services_height - 110, "Enterprise Solutions That Scale")

    c.setFillColor(GREY_TEXT)
    c.setFont("Helvetica", 15)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + services_height - 145,
                        "End-to-end digital transformation services designed for enterprises that demand excellence")

    # Service cards - 3x2 grid
    services = [
        {
            "icon": "{}",
            "title": "Custom Software\nDevelopment",
            "desc": "Enterprise-grade ERP systems, data\nmanagement platforms, and bespoke\napplications built for scale and security.",
            "tags": ["ERP Systems", "SaaS", "APIs"]
        },
        {
            "icon": "</>",
            "title": "Web & Application\nEngineering",
            "desc": "High-performance websites, progressive\nweb apps, and cloud-native applications\nwith enterprise architecture.",
            "tags": ["Web Apps", "PWA", "Cloud"]
        },
        {
            "icon": "AI",
            "title": "AI & Intelligent\nAutomation",
            "desc": "Machine learning, NLP, computer vision,\nand RPA solutions that transform\noperations and decision-making.",
            "tags": ["ML/AI", "RPA", "NLP"]
        },
        {
            "icon": "UX",
            "title": "Digital Experience\n& CX Design",
            "desc": "User experience strategy, interface design,\nand customer journey optimization\nthat drives engagement and conversion.",
            "tags": ["UX/UI", "CX", "Design Systems"]
        },
        {
            "icon": "AD",
            "title": "Programmatic\nAdvertising",
            "desc": "Data-driven, high-tech programmatic\nadvertising with AI-optimized targeting,\nreal-time bidding, and attribution.",
            "tags": ["DSP", "RTB", "Attribution"]
        },
        {
            "icon": "SEO",
            "title": "Advanced Technical\nSEO & Analytics",
            "desc": "Enterprise-scale technical SEO, schema\narchitecture, site performance, and\ndata analytics for market dominance.",
            "tags": ["Technical SEO", "Analytics", "Schema"]
        },
    ]

    card_w = 340
    card_h = 280
    gap = 30
    start_x = (PAGE_WIDTH - (3 * card_w + 2 * gap)) / 2
    start_y = current_y + services_height - 200

    for idx, svc in enumerate(services):
        col = idx % 3
        row = idx // 3
        cx = start_x + col * (card_w + gap)
        cy = start_y - row * (card_h + gap) - card_h

        # Card background
        c.setFillColor(WHITE)
        c.setStrokeColor(HexColor("#e5e7eb"))
        c.setLineWidth(1)
        c.roundRect(cx, cy, card_w, card_h, 12, fill=1, stroke=1)

        # Top accent line
        c.setFillColor(PURPLE)
        c.rect(cx, cy + card_h - 4, card_w, 4, fill=1, stroke=0)

        # Icon circle
        c.setFillColor(HexColor("#ede9fe"))
        c.circle(cx + 40, cy + card_h - 50, 25, fill=1, stroke=0)
        c.setFillColor(PURPLE)
        c.setFont("Helvetica-Bold", 14)
        c.drawCentredString(cx + 40, cy + card_h - 56, svc["icon"])

        # Title
        c.setFillColor(BLACK)
        c.setFont("Helvetica-Bold", 19)
        title_lines = svc["title"].split("\n")
        for i, line in enumerate(title_lines):
            c.drawString(cx + 80, cy + card_h - 42 - i * 24, line)

        # Description
        c.setFillColor(GREY_TEXT)
        c.setFont("Helvetica", 12)
        desc_lines = svc["desc"].split("\n")
        for i, line in enumerate(desc_lines):
            c.drawString(cx + 25, cy + card_h - 110 - i * 18, line)

        # Tags
        tag_x = cx + 25
        for tag in svc["tags"]:
            tag_w = len(tag) * 7.5 + 16
            c.setFillColor(HexColor("#f3f0ff"))
            draw_rounded_rect(c, tag_x, cy + 20, tag_w, 28, 14)
            c.setFillColor(PURPLE)
            c.setFont("Helvetica", 10)
            c.drawString(tag_x + 8, cy + 29, tag)
            tag_x += tag_w + 8

    # "View All Solutions" link
    c.setFillColor(PURPLE)
    c.setFont("Helvetica-Bold", 15)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + 30, "View All Solutions  ->")

    # =========================================================
    # SECTION 5: WHY DALAXI
    # =========================================================
    why_height = 750
    current_y -= why_height
    c.setFillColor(BLACK)
    c.rect(0, current_y, PAGE_WIDTH, why_height, fill=1, stroke=0)

    # Decorative grid
    c.setStrokeColor(Color(1, 1, 1, alpha=0.03))
    c.setLineWidth(0.5)
    for i in range(0, PAGE_WIDTH, 80):
        c.line(i, current_y, i, current_y + why_height)

    # Left content
    c.setFillColor(BLUE)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(80, current_y + why_height - 80, "WHY DALAXI")

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 40)
    c.drawString(80, current_y + why_height - 130, "The Enterprise Edge")
    c.setFont("Helvetica-Bold", 40)
    c.drawString(80, current_y + why_height - 180, "Your Business Needs")

    c.setFillColor(Color(1, 1, 1, alpha=0.7))
    c.setFont("Helvetica", 15)
    c.drawString(80, current_y + why_height - 230,
                 "We don't just deliver technology - we architect")
    c.drawString(80, current_y + why_height - 252,
                 "competitive advantage through intelligent systems")
    c.drawString(80, current_y + why_height - 274,
                 "designed for your industry's specific challenges.")

    # Differentiator cards
    differentiators = [
        ("01", "Industry-Specific Expertise",
         "Deep domain knowledge across BFSI, healthcare,\nretail, manufacturing, and telecom sectors."),
        ("02", "AI-First Approach",
         "Every solution leverages artificial intelligence for\nsmarter automation and predictive insights."),
        ("03", "End-to-End Delivery",
         "From strategy to deployment to managed services -\na single partner for your digital transformation."),
        ("04", "Enterprise-Grade Security",
         "SOC 2 compliant infrastructure with zero-trust\narchitecture and data sovereignty guarantees."),
    ]

    diff_y = current_y + why_height - 360
    for num, title, desc in differentiators:
        # Number
        c.setFillColor(BLUE)
        c.setFont("Helvetica-Bold", 28)
        c.drawString(80, diff_y, num)

        # Title
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 18)
        c.drawString(140, diff_y, title)

        # Desc
        c.setFillColor(Color(1, 1, 1, alpha=0.6))
        c.setFont("Helvetica", 12)
        lines = desc.split("\n")
        for i, line in enumerate(lines):
            c.drawString(140, diff_y - 25 - i * 16, line)

        # Divider
        c.setStrokeColor(Color(1, 1, 1, alpha=0.1))
        c.line(80, diff_y - 65, 550, diff_y - 65)

        diff_y -= 90

    # Right side - large decorative element
    c.setFillColor(Color(0.21, 0.09, 0.48, alpha=0.4))
    c.circle(950, current_y + why_height / 2, 250, fill=1, stroke=0)
    c.setFillColor(Color(0.1, 0.02, 0.74, alpha=0.3))
    c.circle(900, current_y + why_height / 2 - 50, 150, fill=1, stroke=0)

    # Metric highlight on the right
    c.setFillColor(Color(1, 1, 1, alpha=0.1))
    draw_rounded_rect(c, 700, current_y + 200, 420, 300, 16)

    metrics = [
        ("99.9%", "Uptime SLA"),
        ("40%", "Avg Cost Reduction"),
        ("3x", "Faster Time to Market"),
        ("24/7", "Dedicated Support"),
    ]
    met_y = current_y + 440
    for val, label in metrics:
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 30)
        c.drawString(740, met_y, val)
        c.setFillColor(Color(1, 1, 1, alpha=0.5))
        c.setFont("Helvetica", 13)
        c.drawString(870, met_y + 5, label)
        met_y -= 60

    # =========================================================
    # SECTION 6: INDUSTRIES WE SERVE
    # =========================================================
    industries_height = 700
    current_y -= industries_height
    c.setFillColor(WHITE)
    c.rect(0, current_y, PAGE_WIDTH, industries_height, fill=1, stroke=0)

    c.setFillColor(PURPLE)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + industries_height - 60, "INDUSTRIES")

    c.setFillColor(BLACK)
    c.setFont("Helvetica-Bold", 40)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + industries_height - 110, "Driving Innovation Across Sectors")

    industries = [
        ("Banking &\nFinancial Services", "Digital banking, fintech\nintegrations, fraud detection,\nregulatory compliance"),
        ("Healthcare &\nLife Sciences", "EMR systems, telemedicine,\nclinical analytics, HIPAA-\ncompliant solutions"),
        ("Retail &\nE-Commerce", "Omnichannel platforms,\ninventory optimization,\npersonalization engines"),
        ("Manufacturing\n& Logistics", "Smart factory, supply chain\noptimization, predictive\nmaintenance, IoT"),
        ("Telecom &\nMedia", "Network optimization, OTT\nplatforms, subscriber analytics,\n5G solutions"),
        ("Energy &\nUtilities", "Smart grid, asset management,\nrenewable energy analytics,\nIoT monitoring"),
    ]

    ind_card_w = 170
    ind_card_h = 250
    ind_gap = 18
    ind_start_x = (PAGE_WIDTH - (6 * ind_card_w + 5 * ind_gap)) / 2
    ind_y = current_y + industries_height - 200

    for idx, (title, desc) in enumerate(industries):
        ix = ind_start_x + idx * (ind_card_w + ind_gap)
        iy = ind_y - ind_card_h

        # Card
        c.setFillColor(GREY_BG)
        c.setStrokeColor(HexColor("#e5e7eb"))
        c.setLineWidth(0.5)
        c.roundRect(ix, iy, ind_card_w, ind_card_h, 10, fill=1, stroke=1)

        # Image placeholder
        c.setFillColor(PURPLE)
        c.rect(ix, iy + ind_card_h - 80, ind_card_w, 80, fill=1, stroke=0)
        c.setFillColor(Color(1, 1, 1, alpha=0.3))
        c.setFont("Helvetica", 10)
        c.drawCentredString(ix + ind_card_w / 2, iy + ind_card_h - 45, "[Industry Image]")

        # Title
        c.setFillColor(BLACK)
        c.setFont("Helvetica-Bold", 13)
        tlines = title.split("\n")
        for i, tl in enumerate(tlines):
            c.drawString(ix + 12, iy + ind_card_h - 105 - i * 16, tl)

        # Description
        c.setFillColor(GREY_TEXT)
        c.setFont("Helvetica", 10)
        dlines = desc.split("\n")
        for i, dl in enumerate(dlines):
            c.drawString(ix + 12, iy + ind_card_h - 150 - i * 14, dl)

    # Bottom note
    c.setFillColor(GREY_TEXT)
    c.setFont("Helvetica", 13)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + 50,
                        "We also serve Government, Education, Real Estate, and Automotive industries")

    # =========================================================
    # SECTION 7: TECHNOLOGY PARTNERSHIP & APPROACH
    # =========================================================
    tech_height = 550
    current_y -= tech_height
    c.setFillColor(GREY_BG)
    c.rect(0, current_y, PAGE_WIDTH, tech_height, fill=1, stroke=0)

    c.setFillColor(PURPLE)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + tech_height - 60, "OUR APPROACH")

    c.setFillColor(BLACK)
    c.setFont("Helvetica-Bold", 40)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + tech_height - 110, "The Dalaxi Framework")

    c.setFillColor(GREY_TEXT)
    c.setFont("Helvetica", 15)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + tech_height - 145,
                        "Our proprietary 4-phase delivery methodology ensures predictable outcomes")

    # 4-phase framework
    phases = [
        ("DISCOVER", "Deep-dive into business\nprocesses, pain points,\nand technology landscape", "1"),
        ("ARCHITECT", "Design scalable solutions\nwith enterprise security\nand integration strategy", "2"),
        ("ENGINEER", "Agile development with\nCI/CD, automated testing,\nand quality assurance", "3"),
        ("OPTIMIZE", "Continuous monitoring,\nAI-driven improvements,\nand managed services", "4"),
    ]

    phase_w = 240
    phase_gap = 30
    phase_start_x = (PAGE_WIDTH - (4 * phase_w + 3 * phase_gap)) / 2
    phase_y = current_y + tech_height - 220

    for idx, (title, desc, num) in enumerate(phases):
        px = phase_start_x + idx * (phase_w + phase_gap)
        py = phase_y - 220

        # Card
        c.setFillColor(WHITE)
        c.roundRect(px, py, phase_w, 220, 12, fill=1, stroke=0)

        # Phase number circle
        c.setFillColor(PURPLE)
        c.circle(px + phase_w / 2, py + 185, 25, fill=1, stroke=0)
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 20)
        c.drawCentredString(px + phase_w / 2, py + 178, num)

        # Title
        c.setFillColor(BLACK)
        c.setFont("Helvetica-Bold", 18)
        c.drawCentredString(px + phase_w / 2, py + 135, title)

        # Description
        c.setFillColor(GREY_TEXT)
        c.setFont("Helvetica", 12)
        dlines = desc.split("\n")
        for i, dl in enumerate(dlines):
            c.drawCentredString(px + phase_w / 2, py + 100 - i * 17, dl)

        # Arrow between phases
        if idx < 3:
            ax = px + phase_w + 5
            c.setFillColor(PURPLE)
            c.setFont("Helvetica-Bold", 24)
            c.drawCentredString(ax + phase_gap / 2, py + 110, "->")

    # =========================================================
    # SECTION 8: TECHNOLOGY PARTNERS
    # =========================================================
    partners_height = 250
    current_y -= partners_height
    c.setFillColor(WHITE)
    c.rect(0, current_y, PAGE_WIDTH, partners_height, fill=1, stroke=0)

    c.setFillColor(PURPLE)
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + partners_height - 50, "TECHNOLOGY PARTNERS")

    c.setFillColor(BLACK)
    c.setFont("Helvetica-Bold", 32)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + partners_height - 90, "Built on World-Class Technology")

    # Partner logos
    partners = ["Microsoft", "AWS", "Google Cloud", "Salesforce", "SAP", "Oracle", "ServiceNow"]
    part_x = 80
    part_gap = (PAGE_WIDTH - 160) / len(partners)
    for p in partners:
        c.setFillColor(HexColor("#f3f4f6"))
        draw_rounded_rect(c, part_x, current_y + 40, part_gap - 20, 60, 8)
        c.setFillColor(GREY_TEXT)
        c.setFont("Helvetica-Bold", 12)
        c.drawCentredString(part_x + (part_gap - 20) / 2, current_y + 63, p)
        part_x += part_gap

    # =========================================================
    # SECTION 9: CASE STUDY HIGHLIGHT
    # =========================================================
    case_height = 500
    current_y -= case_height
    draw_gradient_rect(c, 0, current_y, PAGE_WIDTH, case_height, PURPLE, DARK_PURPLE)

    c.setFillColor(Color(1, 1, 1, alpha=0.8))
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + case_height - 60, "FEATURED CASE STUDY")

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 36)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + case_height - 110,
                        "How We Transformed Operations for a Fortune 500 Client")

    # Case study card
    c.setFillColor(Color(1, 1, 1, alpha=0.08))
    draw_rounded_rect(c, 80, current_y + 60, PAGE_WIDTH - 160, 300, 16)

    # Case study metrics
    case_metrics = [
        ("60%", "Reduction in\nOperational Costs"),
        ("3x", "Improvement in\nProcessing Speed"),
        ("$50M+", "Annual Revenue\nImpact"),
        ("99.99%", "System\nUptime"),
    ]

    cm_x = 150
    for val, label in case_metrics:
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 42)
        c.drawCentredString(cm_x + 90, current_y + 260, val)
        c.setFillColor(Color(1, 1, 1, alpha=0.6))
        c.setFont("Helvetica", 13)
        llines = label.split("\n")
        for i, ll in enumerate(llines):
            c.drawCentredString(cm_x + 90, current_y + 220 - i * 17, ll)
        cm_x += 240

    # Quote
    c.setFillColor(Color(1, 1, 1, alpha=0.9))
    c.setFont("Helvetica-Oblique", 16)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + 140,
                        '"Dalaxi didn\'t just deliver a project - they became a strategic technology partner')
    c.drawCentredString(PAGE_WIDTH / 2, current_y + 118,
                        'that fundamentally changed how we operate and compete."')

    c.setFillColor(Color(1, 1, 1, alpha=0.5))
    c.setFont("Helvetica", 13)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + 88, "— CTO, Fortune 500 Enterprise Client")

    # =========================================================
    # SECTION 10: CTA SECTION
    # =========================================================
    cta_height = 400
    current_y -= cta_height
    c.setFillColor(BLACK)
    c.rect(0, current_y, PAGE_WIDTH, cta_height, fill=1, stroke=0)

    # Decorative
    c.setFillColor(Color(0.21, 0.09, 0.48, alpha=0.3))
    c.circle(200, current_y + 200, 300, fill=1, stroke=0)
    c.circle(1000, current_y + 200, 250, fill=1, stroke=0)

    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 44)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + cta_height - 120,
                        "Ready to Transform Your Business?")

    c.setFillColor(Color(1, 1, 1, alpha=0.7))
    c.setFont("Helvetica", 17)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + cta_height - 170,
                        "Let's discuss how Dalaxi can architect the intelligent systems your enterprise needs.")

    # CTA buttons
    btn_y = current_y + cta_height - 250
    c.setFillColor(BLUE)
    draw_rounded_rect(c, PAGE_WIDTH / 2 - 230, btn_y, 220, 55, 8)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(PAGE_WIDTH / 2 - 120, btn_y + 19, "Get a Free Assessment")

    c.setStrokeColor(WHITE)
    c.setLineWidth(1.5)
    c.roundRect(PAGE_WIDTH / 2 + 10, btn_y, 220, 55, 8, fill=0, stroke=1)
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(PAGE_WIDTH / 2 + 120, btn_y + 19, "Call +92-XXX-XXXXXXX")

    # Contact info
    c.setFillColor(Color(1, 1, 1, alpha=0.5))
    c.setFont("Helvetica", 13)
    c.drawCentredString(PAGE_WIDTH / 2, current_y + 50,
                        "info@dalaxi.com  |  Lahore, Pakistan  |  Available 24/7 for Enterprise Clients")

    # =========================================================
    # SECTION 11: FOOTER
    # =========================================================
    footer_height = 350
    current_y -= footer_height
    c.setFillColor(HexColor("#050505"))
    c.rect(0, current_y, PAGE_WIDTH, footer_height, fill=1, stroke=0)

    # Top line
    c.setStrokeColor(Color(1, 1, 1, alpha=0.1))
    c.setLineWidth(1)
    c.line(60, current_y + footer_height - 10, PAGE_WIDTH - 60, current_y + footer_height - 10)

    # Logo
    c.setFillColor(WHITE)
    c.setFont("Helvetica-Bold", 26)
    c.drawString(80, current_y + footer_height - 60, "DALAXI")

    c.setFillColor(Color(1, 1, 1, alpha=0.5))
    c.setFont("Helvetica", 12)
    c.drawString(80, current_y + footer_height - 85, "Simplifying Complexity. Scaling Intelligence.")

    # Footer columns
    footer_cols = [
        ("Solutions", ["Custom Software", "Web Engineering", "AI & Automation",
                       "Digital CX", "Programmatic Ads", "Technical SEO"]),
        ("Industries", ["Banking & Finance", "Healthcare", "Retail & E-Commerce",
                        "Manufacturing", "Telecom & Media", "Energy"]),
        ("Company", ["About Us", "Leadership", "Careers", "Case Studies",
                     "Blog", "Contact"]),
        ("Connect", ["LinkedIn", "Twitter/X", "GitHub", "info@dalaxi.com",
                     "+92-XXX-XXXXXXX", "Lahore, Pakistan"]),
    ]

    col_x = 400
    for title, items in footer_cols:
        c.setFillColor(WHITE)
        c.setFont("Helvetica-Bold", 14)
        c.drawString(col_x, current_y + footer_height - 55, title)

        c.setFillColor(Color(1, 1, 1, alpha=0.4))
        c.setFont("Helvetica", 12)
        item_y = current_y + footer_height - 85
        for item in items:
            c.drawString(col_x, item_y, item)
            item_y -= 22
        col_x += 190

    # Copyright bar
    c.setStrokeColor(Color(1, 1, 1, alpha=0.08))
    c.line(60, current_y + 40, PAGE_WIDTH - 60, current_y + 40)

    c.setFillColor(Color(1, 1, 1, alpha=0.3))
    c.setFont("Helvetica", 11)
    c.drawString(80, current_y + 15, "2024-2026 Dalaxi. All rights reserved.")
    c.drawRightString(PAGE_WIDTH - 80, current_y + 15,
                      "Privacy Policy  |  Terms of Service  |  Cookie Policy")

    # Save
    c.save()
    print("Mockup saved successfully!")

if __name__ == "__main__":
    create_mockup()
