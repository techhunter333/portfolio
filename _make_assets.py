"""Generate OG card, project stills, and updated resume.pdf."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.lib.colors import HexColor, white, black

ROOT = Path(r"D:\portfolio")
ASSETS = ROOT / "assets"
PROJ = ASSETS / "projects"
ASSETS.mkdir(exist_ok=True)
PROJ.mkdir(exist_ok=True)

def font(size, bold=False):
    candidates = [
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def rounded(draw, box, r, fill):
    draw.rounded_rectangle(box, radius=r, fill=fill)

# --- OG 1200x630 ---
og = Image.new("RGB", (1200, 630), "#0a0a0a")
d = ImageDraw.Draw(og)
# faint rings
for rx, ry, w in ((520, 220, 2), (400, 280, 1), (580, 160, 1)):
    d.ellipse([600 - rx, 315 - ry, 600 + rx, 315 + ry], outline="#2a2a2a", width=w)
d.rounded_rectangle([80, 80, 1120, 550], radius=28, outline="#333333", width=2)
# JR mark
d.rounded_rectangle([140, 220, 280, 360], radius=28, fill="#ffffff")
d.text((210, 290), "JR", font=font(52, True), fill="#0a0a0a", anchor="mm")
d.text((320, 250), "JAIMIN RANA", font=font(48, True), fill="#ffffff", anchor="lm")
d.text((320, 318), "QA Engineer  ·  Python Developer", font=font(24), fill="#a3a3a3", anchor="lm")
d.text((320, 370), "optimusbot.dev", font=font(22), fill="#737373", anchor="lm")
d.line([(320, 400), (980, 400)], fill="#262626", width=1)
d.text((320, 440), "Product QA  ·  Security  ·  Flask", font=font(18), fill="#737373", anchor="lm")
og.save(ASSETS / "og.png", "PNG", optimize=True)

def ui_chrome(draw, w, h, title):
    d = draw
    d.rectangle([0, 0, w, h], fill="#111111")
    d.rounded_rectangle([24, 24, w - 24, h - 24], radius=18, fill="#0a0a0a", outline="#2a2a2a", width=2)
    d.rounded_rectangle([24, 24, w - 24, 78], radius=18, fill="#141414")
    d.rectangle([24, 60, w - 24, 78], fill="#141414")
    for i, c in enumerate(("#3a3a3a", "#2e2e2e", "#262626")):
        d.ellipse([44 + i * 18, 42, 54 + i * 18, 52], fill=c)
    d.text((120, 51), title, font=font(16, True), fill="#e5e5e5", anchor="lm")

# CyberSuite still
cs = Image.new("RGB", (960, 540), "#111111")
d = ImageDraw.Draw(cs)
ui_chrome(d, 960, 540, "cybersuite.in  ·  security suite")
# sidebar
d.rounded_rectangle([44, 96, 250, 500], radius=12, fill="#121212", outline="#262626")
tools = ["Dashboard", "CryptoGuard", "Hash Lab", "File Locker", "Secure Paste"]
for i, t in enumerate(tools):
    y = 120 + i * 48
    if i == 0:
        d.rounded_rectangle([56, y - 10, 238, y + 26], radius=8, fill="#1f1f1f")
    d.text((72, y + 8), t, font=font(15, i == 0), fill="#fafafa" if i == 0 else "#8a8a8a", anchor="lm")
# main tiles
tiles = [("AES", "Encrypt"), ("HMAC", "Sign"), ("OTP", "Generate"), ("Scan", "Headers")]
for i, (a, b) in enumerate(tiles):
    x = 274 + (i % 2) * 320
    y = 108 + (i // 2) * 190
    d.rounded_rectangle([x, y, x + 300, y + 170], radius=14, fill="#141414", outline="#2a2a2a")
    d.rounded_rectangle([x + 18, y + 22, x + 62, y + 66], radius=10, fill="#ffffff")
    d.text((x + 40, y + 44), a[0], font=font(16, True), fill="#111111", anchor="mm")
    d.text((x + 78, y + 38), a, font=font(18, True), fill="#ffffff", anchor="lm")
    d.text((x + 78, y + 64), b, font=font(14), fill="#888888", anchor="lm")
    d.rounded_rectangle([x + 18, y + 118, x + 282, y + 148], radius=8, fill="#1c1c1c")
    d.text((x + 150, y + 133), "Ready", font=font(13), fill="#a3a3a3", anchor="mm")
cs.save(PROJ / "cybersuite.png", "PNG", optimize=True)

# SubGuard still
sg = Image.new("RGB", (960, 540), "#111111")
d = ImageDraw.Draw(sg)
ui_chrome(d, 960, 540, "subguard  ·  local-first subscriptions")
# stats
stats = [("12", "Active"), ("$86", "This month"), ("3", "Due soon")]
for i, (n, lab) in enumerate(stats):
    x = 48 + i * 300
    d.rounded_rectangle([x, 100, x + 280, 200], radius=14, fill="#141414", outline="#2a2a2a")
    d.text((x + 24, 132), n, font=font(28, True), fill="#ffffff", anchor="lm")
    d.text((x + 24, 172), lab, font=font(14), fill="#888888", anchor="lm")
# list
rows = [("Netflix", "$15.49", "8 days"), ("iCloud+", "$2.99", "12 days"), ("Figma", "$12.00", "21 days")]
d.rounded_rectangle([48, 220, 912, 500], radius=14, fill="#121212", outline="#2a2a2a")
for i, (name, price, due) in enumerate(rows):
    y = 250 + i * 78
    d.text((72, y), name, font=font(18, True), fill="#f5f5f5", anchor="lm")
    d.text((72, y + 26), due, font=font(13), fill="#737373", anchor="lm")
    d.text((860, y + 8), price, font=font(18, True), fill="#ffffff", anchor="rm")
    if i < 2:
        d.line([(72, y + 52), (888, y + 52)], fill="#262626", width=1)
sg.save(PROJ / "subguard.png", "PNG", optimize=True)

# Expense Tracker still
ex = Image.new("RGB", (960, 540), "#111111")
d = ImageDraw.Draw(ex)
ui_chrome(d, 960, 540, "expense tracker  ·  budgets & charts")
stats = [("$2,480", "Spent"), ("$720", "Left"), ("6", "Categories")]
for i, (n, lab) in enumerate(stats):
    x = 48 + i * 300
    d.rounded_rectangle([x, 100, x + 280, 196], radius=14, fill="#141414", outline="#2a2a2a")
    d.text((x + 24, 128), n, font=font(26, True), fill="#ffffff", anchor="lm")
    d.text((x + 24, 168), lab, font=font(14), fill="#888888", anchor="lm")
d.rounded_rectangle([48, 216, 560, 500], radius=14, fill="#121212", outline="#2a2a2a")
d.text((72, 246), "This month", font=font(15, True), fill="#f5f5f5", anchor="lm")
bars = [("Groceries", 0.78), ("Rent", 0.92), ("Transport", 0.46), ("Utilities", 0.58)]
for i, (name, pct) in enumerate(bars):
    y = 286 + i * 50
    d.text((72, y), name, font=font(14), fill="#a3a3a3", anchor="lm")
    d.rounded_rectangle([220, y - 6, 532, y + 10], radius=5, fill="#1c1c1c")
    d.rounded_rectangle([220, y - 6, 220 + int(312 * pct), y + 10], radius=5, fill="#e5e5e5")
d.rounded_rectangle([580, 216, 912, 500], radius=14, fill="#121212", outline="#2a2a2a")
tx = [("Market", "-$64.20"), ("Salary", "+$2,400"), ("Fuel", "-$28.00"), ("Power", "-$41.50")]
d.text((604, 246), "Recent", font=font(15, True), fill="#f5f5f5", anchor="lm")
for i, (name, amt) in enumerate(tx):
    y = 292 + i * 48
    d.text((604, y), name, font=font(14), fill="#d4d4d4", anchor="lm")
    d.text((888, y), amt, font=font(14, True), fill="#fafafa", anchor="rm")
    if i < 3:
        d.line([(604, y + 22), (888, y + 22)], fill="#262626", width=1)
ex.save(PROJ / "expense.png", "PNG", optimize=True)

# --- Resume PDF (Google-recommended clean 1-page ATS sans-serif layout) ---
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import stringWidth

FONT_REG = "Helvetica"
FONT_BOLD = "Helvetica-Bold"
FONT_ITAL = "Helvetica-Oblique"
try:
    pdfmetrics.registerFont(TTFont("Calibri", r"C:\Windows\Fonts\calibri.ttf"))
    pdfmetrics.registerFont(TTFont("Calibri-Bold", r"C:\Windows\Fonts\calibrib.ttf"))
    pdfmetrics.registerFont(TTFont("Calibri-Italic", r"C:\Windows\Fonts\calibrii.ttf"))
    FONT_REG, FONT_BOLD, FONT_ITAL = "Calibri", "Calibri-Bold", "Calibri-Italic"
except Exception:
    pass

out = ROOT / "resume.pdf"
c = pdfcanvas.Canvas(str(out), pagesize=letter)
c.setTitle("Jaimin Rana — Resume")
c.setAuthor("Jaimin Rana")
W, H = letter

ink = HexColor("#111827")
body_ink = HexColor("#1F2937")
mute = HexColor("#4B5563")
link_blue = HexColor("#1D4ED8")
rule_color = HexColor("#CBD5E1")
accent_rule = HexColor("#111827")

left = 0.50 * inch
right = W - 0.50 * inch
usable_w = right - left
y = H - 0.44 * inch

def draw_rule(yy, color=rule_color, width=0.65):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(left, yy, right, yy)

def draw_section(title, yy):
    c.setFillColor(ink)
    c.setFont(FONT_BOLD, 10.8)
    c.drawString(left, yy, title)
    draw_rule(yy - 3.2, accent_rule, 0.75)
    return yy - 15.5

def draw_link_text(x, yy, txt, url, font_name=FONT_REG, size=9.6, color=link_blue, underline=True):
    w = stringWidth(txt, font_name, size)
    c.setFont(font_name, size)
    c.setFillColor(color)
    c.drawString(x, yy, txt)
    if underline:
        c.setStrokeColor(color)
        c.setLineWidth(0.45)
        c.line(x, yy - 1.5, x + w, yy - 1.5)
    c.linkURL(url, (x - 1, yy - 3, x + w + 1, yy + size + 1.5), relative=0, Border="[0 0 0]")
    return w

def draw_centered_segments(segments, yy, font_name, size, base_color):
    total_w = sum(stringWidth(txt, font_name, size) for txt, _ in segments)
    x = (W - total_w) / 2
    for txt, url in segments:
        if url:
            w = draw_link_text(x, yy, txt, url, font_name, size, link_blue, underline=True)
        else:
            w = stringWidth(txt, font_name, size)
            c.setFont(font_name, size)
            c.setFillColor(base_color)
            c.drawString(x, yy, txt)
        x += w

def draw_inline_segments(x, yy, segments, font_name, size, base_color):
    for txt, url in segments:
        if url:
            w = draw_link_text(x, yy, txt, url, font_name, size, link_blue, underline=True)
        else:
            w = stringWidth(txt, font_name, size)
            c.setFont(font_name, size)
            c.setFillColor(base_color)
            c.drawString(x, yy, txt)
        x += w
    return x

def draw_wrap(text, yy, x_start=None, leading=12.6, size=9.8, font_name=FONT_REG, color=body_ink):
    if x_start is None:
        x_start = left
    words = text.split()
    line = ""
    c.setFont(font_name, size)
    c.setFillColor(color)
    max_w = right - x_start
    for w in words:
        trial = (line + " " + w).strip()
        if stringWidth(trial, font_name, size) > max_w:
            c.drawString(x_start, yy, line)
            yy -= leading
            line = w
        else:
            line = trial
    if line:
        c.drawString(x_start, yy, line)
        yy -= leading
    return yy

def draw_bullet(text, yy, leading=12.2, size=9.7):
    c.setFont(FONT_BOLD, size)
    c.setFillColor(ink)
    c.drawString(left + 4, yy, "•")
    return draw_wrap(text, yy, x_start=left + 13, leading=leading, size=size, font_name=FONT_REG, color=body_ink)

# --- HEADER ---
c.setFillColor(ink)
c.setFont(FONT_BOLD, 22)
c.drawCentredString(W / 2, y, "JAIMIN RANA")
y -= 15.0
c.setFont(FONT_REG, 10.2)
c.setFillColor(mute)
c.drawCentredString(W / 2, y, "Product Quality Assurance  ·  Python Developer  ·  Cybersecurity")
y -= 14.5
draw_centered_segments([
    ("Surat, India   |   ", None),
    ("techhunter333@proton.me", "mailto:techhunter333@proton.me"),
    ("   |   ", None),
    ("optimusbot.dev", "https://optimusbot.dev/"),
    ("   |   ", None),
    ("cybersuite.in", "https://www.cybersuite.in/"),
], y, FONT_REG, 9.7, mute)
y -= 13.5
draw_centered_segments([
    ("LinkedIn: ", None),
    ("linkedin.com/in/jaimin-r-cyber", "https://www.linkedin.com/in/jaimin-r-cyber/"),
    ("     |     GitHub: ", None),
    ("github.com/techhunter333", "https://github.com/techhunter333"),
], y, FONT_REG, 9.7, mute)
y -= 17.0

# --- SUMMARY ---
y = draw_section("SUMMARY", y)
summary = (
    "Detail-oriented Product Quality Assurance specialist with hands-on manual QA experience validating Grok web & mobile "
    "releases at SpaceXSI, curating AI evaluation datasets at Labelbox, and executing software QA at Testbytes. "
    "Combines functional, regression, compatibility, exploratory, and Gujarati localization QA with Python/Flask "
    "development (CyberSuite, SubGuard) and Google Professional cybersecurity credentials."
)
y = draw_wrap(summary, y, leading=12.6, size=9.7) - 5

# --- EXPERIENCE ---
y = draw_section("EXPERIENCE", y)

# 1. SpaceXSI
c.setFont(FONT_BOLD, 10.4)
c.setFillColor(ink)
c.drawString(left, y, "SpaceXSI (SpaceX Super Intelligence)")
c.setFont(FONT_ITAL, 9.5)
c.setFillColor(mute)
c.drawRightString(right, y, "Palo Alto, CA · Remote")
y -= 12.8

c.setFont(FONT_BOLD, 9.8)
c.setFillColor(ink)
c.drawString(left, y, "Product Quality Assurance")
c.setFont(FONT_ITAL, 9.4)
c.setFillColor(mute)
c.drawRightString(right, y, "Dec 2025 – Present")
y -= 12.4
for b in [
    "Actively contribute to Grok quality assurance by testing new features, isolating defects, and validating UX across web and mobile platforms.",
    "Deliver detailed bug reports, clear reproduction steps, and actionable engineering feedback to improve release reliability and performance.",
    "Partner closely with engineers and product teams in a fast-paced AI release cadence to ship high-quality updates.",
]:
    y = draw_bullet(b, y)
y -= 2.5

c.setFont(FONT_BOLD, 9.8)
c.setFillColor(ink)
c.drawString(left, y, "Localization Tutor")
c.setFont(FONT_ITAL, 9.4)
c.setFillColor(mute)
c.drawRightString(right, y, "Nov 2025 – Dec 2025 (2 mos)")
y -= 12.4
for b in [
    "Translated X/Grok application interface strings into Gujarati while verifying cultural nuance and linguistic accuracy.",
    "Validated localized UI rendering, wrapping, and layout integrity across device locales.",
]:
    y = draw_bullet(b, y)
y -= 5.5

# 2. Labelbox
c.setFont(FONT_BOLD, 10.3)
c.setFillColor(ink)
c.drawString(left, y, "Labelbox  —  AI Data Engineer (Part-time)")
c.setFont(FONT_ITAL, 9.4)
c.setFillColor(mute)
c.drawRightString(right, y, "Dec 2024 – Nov 2025  |  San Francisco, CA · Remote")
y -= 12.4
for b in [
    "Curated, structured, and audited high-signal training and evaluation datasets supporting production AI models.",
    "Reviewed model outputs against strict quality rubrics to surface edge cases, inaccuracies, and dataset inconsistencies.",
]:
    y = draw_bullet(b, y)
y -= 5.5

# 3. Testbytes
c.setFont(FONT_BOLD, 10.3)
c.setFillColor(ink)
c.drawString(left, y, "Testbytes  —  Software Quality Assurance Specialist (Part-time)")
c.setFont(FONT_ITAL, 9.4)
c.setFillColor(mute)
c.drawRightString(right, y, "Jan 2024 – Dec 2024  |  New York, US · Remote")
y -= 12.4
for b in [
    "Executed manual functional, regression, and cross-platform compatibility test plans across client web and mobile builds.",
    "Documented reproducible defects, tracked resolution lifecycles, and verified fixes prior to production sign-off.",
]:
    y = draw_bullet(b, y)
y -= 5.5

# 4. Self-Employed
c.setFont(FONT_BOLD, 10.2)
c.setFillColor(ink)
c.drawString(left, y, "Cybersecurity Projects & Blue Team Focus | Python Web Developer  (Self-Employed)")
c.setFont(FONT_ITAL, 9.4)
c.setFillColor(mute)
c.drawRightString(right, y, "Jan 2021 – Jan 2024  |  Remote")
y -= 12.4
for b in [
    "Built and deployed full-stack Python (Flask/Django) web applications backed by structured manual QA and OWASP Top 10 checks.",
    "Developed Python security automation utilities and maintained a multi-VM Kali Linux homelab for hardening and defensive testing.",
]:
    y = draw_bullet(b, y)
y -= 6

# --- PROJECTS ---
y = draw_section("PROJECTS", y)
projects = [
    (
        "CyberSuite",
        "Python, Flask, MySQL/SQLite, AES/HMAC",
        [("cybersuite.in", "https://www.cybersuite.in/"), ("GitHub", "https://github.com/techhunter333/cybertools-prod-v1.1")],
        "Production multi-tool cybersecurity platform built with modular Flask blueprints featuring AES encryption, hashing, secure paste, file locker, OTP, and header analysis."
    ),
    (
        "SubGuard",
        "Python, Flask, SQLite, Local-first",
        [("github.com/techhunter333/subguard", "https://github.com/techhunter333/subguard")],
        "Local-first subscription manager with renewal tracking, budgets, analytics, import/export, command palette, and security-hardened Flask architecture."
    ),
    (
        "Expense Tracker",
        "Python, Flask, SQLAlchemy",
        [("github.com/techhunter333/expense-tracker-app", "https://github.com/techhunter333/expense-tracker-app")],
        "Personal finance web app featuring category budgets, transaction ledgers, charts, and monochrome dark/light UI without cloud lock-in."
    ),
]
for name, stack, links, desc in projects:
    c.setFont(FONT_BOLD, 10.0)
    c.setFillColor(ink)
    c.drawString(left, y, name)
    nw = stringWidth(name, FONT_BOLD, 10.0)
    c.setFont(FONT_ITAL, 9.3)
    c.setFillColor(mute)
    c.drawString(left + nw + 6, y, f"({stack})")
    sep = "  ·  "
    sep_w = stringWidth(sep, FONT_REG, 9.2)
    total_lw = sum(stringWidth(lt, FONT_REG, 9.2) for lt, _ in links) + sep_w * (len(links) - 1)
    lx = right - total_lw
    for idx_l, (lt, lu) in enumerate(links):
        w_l = draw_link_text(lx, y, lt, lu, FONT_REG, 9.2, link_blue, underline=True)
        lx += w_l
        if idx_l < len(links) - 1:
            c.setFont(FONT_REG, 9.2)
            c.setFillColor(mute)
            c.drawString(lx, y, sep)
            lx += sep_w
    y -= 12.2
    y = draw_bullet(desc, y, leading=12.0, size=9.6) - 3

y -= 3

# --- TECHNICAL SKILLS ---
y = draw_section("TECHNICAL SKILLS", y)
skills = [
    ("QA & Testing:", "Manual Testing, Functional, Regression, Mobile (Android), Web QA, Localization QA, Exploratory, Compatibility, Defect Tracking, OWASP Top 10"),
    ("Development:", "Python, Flask, Django, FastAPI, JavaScript, HTML/CSS, REST APIs, Git / GitHub"),
    ("Security & Ops:", "Burp Suite, Wireshark, Nmap, Kali Linux, AES / Hashing, Secure Coding, PostgreSQL, MySQL, SQLite, Linux, Google Cloud IAM"),
    ("Languages:", "Gujarati (Native), Hindi (Native), English (Professional)"),
]
for lab, rest in skills:
    c.setFont(FONT_BOLD, 9.7)
    c.setFillColor(ink)
    lw = stringWidth(lab + "  ", FONT_BOLD, 9.7)
    c.drawString(left, y, lab)
    words = rest.split()
    buf = ""
    first = True
    x0 = left + lw
    c.setFont(FONT_REG, 9.6)
    c.setFillColor(body_ink)
    for w in words:
        trial = (buf + " " + w).strip()
        start = x0 if first else left
        if stringWidth(trial, FONT_REG, 9.6) > (right - start):
            c.drawString(start, y, buf)
            y -= 12.0
            buf = w
            first = False
            x0 = left
        else:
            buf = trial
    if buf:
        c.drawString(x0 if first else left, y, buf)
        y -= 13.4

y -= 3

# --- EDUCATION ---
y = draw_section("EDUCATION", y)
c.setFont(FONT_BOLD, 10.0)
c.setFillColor(ink)
c.drawString(left, y, "PP Savani University")
edu1_x = left + stringWidth("PP Savani University", FONT_BOLD, 10.0)
c.setFont(FONT_REG, 9.7)
c.setFillColor(body_ink)
c.drawString(edu1_x, y, "  —  Master of Computer Applications (MCA)")
c.setFont(FONT_ITAL, 9.4)
c.setFillColor(mute)
c.drawRightString(right, y, "2024 – 2026")
y -= 13.8

c.setFont(FONT_BOLD, 10.0)
c.setFillColor(ink)
c.drawString(left, y, "Veer Narmad South Gujarat University")
edu2_x = left + stringWidth("Veer Narmad South Gujarat University", FONT_BOLD, 10.0)
c.setFont(FONT_REG, 9.7)
c.setFillColor(body_ink)
c.drawString(edu2_x, y, "  —  Bachelor of Computer Applications (BCA)")
c.setFont(FONT_ITAL, 9.4)
c.setFillColor(mute)
c.drawRightString(right, y, "2021 – 2024")
y -= 16.5

# --- CERTIFICATIONS (ALL VERIFIED CREDENTIALS CLICKABLE) ---
y = draw_section("CERTIFICATIONS", y)
cert_rows = [
    ("Google Professional: ", [
        ("Cybersecurity", "https://www.coursera.org/account/accomplishments/specialization/AKQQQ9EBW6RF"),
        ("  ·  ", None),
        ("Cloud Cybersecurity", "https://www.coursera.org/account/accomplishments/specialization/MXBPQ51KMPAT"),
        ("  ·  ", None),
        ("IT Support", "https://www.coursera.org/account/accomplishments/specialization/GFJLN9NSLZ5A"),
        ("  (Coursera)", None),
    ]),
    ("Google AI & DeepMind: ", [
        ("Gemini Educator", "https://edu.google.accredible.com/4dd3ffbe-ef44-4c47-81a5-157c3469c609"),
        ("  ·  ", None),
        ("Gemini University Student", "https://edu.google.accredible.com/66f4e6af-4b93-4d05-b975-f26d3e1eb93e"),
        ("  ·  ", None),
        ("Build Your Own SLM", "https://www.skills.google/public_profiles/50ca5458-001e-42e4-a153-550bf9a71043/badges/19623793"),
    ]),
    ("Forage Simulations: ", [
        ("Deloitte Cyber", "https://forage-uploads-prod.s3.amazonaws.com/completion-certificates/9PBTqmSxAf6zZTseP/E9pA6qsdbeyEkp3ti_9PBTqmSxAf6zZTseP_68c6bcc381edf82e82c1d9e0_1757855347909_completion_certificate.pdf"),
        ("  ·  ", None),
        ("Mastercard Cybersecurity", "https://forage-uploads-prod.s3.amazonaws.com/completion-certificates/mfxGwGDp6WkQmtmTf/vcKAB5yYAgvemepGQ_mfxGwGDp6WkQmtmTf_68c6bcc381edf82e82c1d9e0_1757857543063_completion_certificate.pdf"),
        ("  ·  ", None),
        ("Tata Cybersecurity Analyst", "https://forage-uploads-prod.s3.amazonaws.com/completion-certificates/ifobHAoMjQs9s6bKS/gmf3ypEXBj2wvfQWC_ifobHAoMjQs9s6bKS_68c6bcc381edf82e82c1d9e0_1757856258333_completion_certificate.pdf"),
        ("  ·  HP LIFE", None),
    ]),
]
for clab, segs in cert_rows:
    c.setFont(FONT_BOLD, 9.6)
    c.setFillColor(ink)
    c.drawString(left + 4, y, "•")
    c.drawString(left + 13, y, clab)
    clw = stringWidth(clab, FONT_BOLD, 9.6)
    draw_inline_segments(left + 13 + clw, y, segs, FONT_REG, 9.5, body_ink)
    y -= 13.0

c.save()
print("font:", FONT_REG, "final_y:", round(y, 1), "wrote", ASSETS / "og.png", PROJ / "cybersuite.png", PROJ / "subguard.png", PROJ / "expense.png", out)
