"""Generate Obsidian Crystal and Pearl Crystal assets for Krushil Modi's GitHub profile."""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
HERO_DIR = ASSETS / "hero"
UI_DIR = ASSETS / "ui"
SEC_DIR = ASSETS / "sections"
EDU_DIR = ASSETS / "education"
PROJ_DIR = ASSETS / "projects"

ART = Path(r"C:\Users\Aryan\.gemini\antigravity\brain\38c9bc11-0f09-4f4d-85f0-72df4684ac07")
WALLPAPERS = {
    "dark": ART / "midnight_landscape_1795783035889.jpg",
    "light": ART / "arctic_mist_1795783030932.jpg",
}

FONT_PATHS = {
    "bold": r"C:\Windows\Fonts\segoeuib.ttf",
    "semi": r"C:\Windows\Fonts\seguisb.ttf",
    "regular": r"C:\Windows\Fonts\segoeui.ttf",
    "italic": r"C:\Windows\Fonts\segoeuii.ttf",
    "mono": r"C:\Windows\Fonts\consola.ttf",
}

SVG_FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
SVG_MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"


def load_font(style: str, size: int) -> ImageFont.FreeTypeFont:
    p = Path(FONT_PATHS.get(style, FONT_PATHS["regular"]))
    return ImageFont.truetype(str(p if p.exists() else FONT_PATHS["regular"]), size=size)


def cover_resize(img: Image.Image, target_w: int, target_h: int, anchor_y: float = 0.56) -> Image.Image:
    sw, sh = img.size
    scale = max(target_w / sw, target_h / sh)
    nw, nh = int(round(sw * scale)), int(round(sh * scale))
    res = img.resize((nw, nh), Image.Resampling.LANCZOS)
    left = max(0, (nw - target_w) // 2)
    top = max(0, min(nh - target_h, int((nh - target_h) * anchor_y)))
    return res.crop((left, top, left + target_w, top + target_h)).convert("RGBA")


def draw_liquid_glass(canvas: Image.Image, box: tuple[int, int, int, int], radius: int, theme: str, blur_r: int = 34):
    x1, y1, x2, y2 = box
    w, h = x2 - x1, y2 - y1

    pad = 34
    shadow = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle(
        (pad, pad + 9, w + pad, h + pad + 9),
        radius=radius,
        fill=(4, 7, 14, 102 if theme == "dark" else 30),
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(18))
    canvas.alpha_composite(shadow, (x1 - pad, y1 - pad))

    crop = canvas.crop((x1, y1, x2, y2)).filter(ImageFilter.GaussianBlur(blur_r))
    tint = Image.new("RGBA", (w, h), (14, 22, 33, 146) if theme == "dark" else (255, 255, 255, 178))
    frosted = Image.alpha_composite(crop, tint)

    sheen = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sheen)
    for r in range(h // 2):
        frac = 1.0 - r / max(1, h // 2)
        sa = int((22 if theme == "dark" else 52) * (frac ** 2.2))
        if sa > 0:
            sd.line([(0, r), (w, r)], fill=(255, 255, 255, sa))
    frosted = Image.alpha_composite(frosted, sheen)

    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w - 1, h - 1), radius=radius, fill=255)
    canvas.paste(frosted, (x1, y1), mask)

    rim = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    rim_bot = (162, 199, 226, 36) if theme == "dark" else (35, 56, 74, 58)
    ImageDraw.Draw(rim).rounded_rectangle((1, 1, w - 2, h - 2), radius=radius, outline=rim_bot, width=2)

    spec = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    rim_top = (237, 244, 250, 118) if theme == "dark" else (255, 255, 255, 240)
    ImageDraw.Draw(spec).rounded_rectangle((1, 1, w - 2, h - 2), radius=radius, outline=rim_top, width=2)
    amask = Image.new("L", (w, h), 0)
    ad = ImageDraw.Draw(amask)
    fh = max(1, int(h * 0.55))
    for r in range(fh):
        ad.line([(0, r), (w, r)], fill=int(255 * ((1.0 - r / fh) ** 1.6)))
    sr, sg, sb, sa = spec.split()
    spec.putalpha(ImageChops.multiply(sa, amask))
    rim = Image.alpha_composite(rim, spec)
    canvas.alpha_composite(rim, (x1, y1))


def draw_compass_mark(draw: ImageDraw.ImageDraw, cx: int, cy: int, size: int, theme: str):
    """Minimal geometric compass/orbit emblem (subtle nod to avatar without OS branding)."""
    r = size // 2
    ring = (162, 199, 226, 155) if theme == "dark" else (55, 96, 128, 155)
    dot = (237, 244, 250, 245) if theme == "dark" else (35, 56, 74, 245)
    accent = (162, 199, 226, 245) if theme == "dark" else (55, 96, 128, 245)
    draw.arc((cx - r, cy - r, cx + r, cy + r), start=28, end=316, fill=ring, width=3)
    draw.ellipse((cx + int(r * 0.72) - 4, cy - int(r * 0.68) - 4, cx + int(r * 0.72) + 4, cy - int(r * 0.68) + 4), fill=accent)
    # Minimalist peak / vector polyline
    s = int(size * 0.25)
    draw.line([(cx - s, cy + s // 2), (cx - s // 4, cy - s // 2), (cx + s // 5, cy + s // 5), (cx + s, cy - s * 2 // 3)], fill=dot, width=4, joint="curve")


def build_hero(theme: str):
    W, H = 2880, 960  # 1440x480 crisp final
    base = cover_resize(Image.open(WALLPAPERS[theme]), W, H, anchor_y=0.52)

    scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scrim)
    for col in range(1750):
        frac = 1.0 - (col / 1750)
        a = int((110 if theme == "dark" else 135) * (frac ** 1.35))
        c = (6, 10, 16, a) if theme == "dark" else (245, 247, 250, a)
        sd.line([(col, 0), (col, H)], fill=c)
    base = Image.alpha_composite(base, scrim)

    # Top status badge (pure personal identity)
    draw_liquid_glass(base, (112, 64, 1140, 146), radius=41, theme=theme, blur_r=26)

    # Right 3 restrained Liquid Glass capability focus panels
    cards = [
        ((1784, 104, 2768, 324), "DATA ANALYTICS & RESEARCH", "Urban Thermal PINN · Survey ML", "1,661 Grid Cells (Spatial Holdout) · 207 Survey Cohort"),
        ((1716, 366, 2768, 586), "AI & FULL-STACK SYSTEMS", "UPI FraudGuard · Real-Time ML", "XGBoost 0.9591 AUC · FastAPI · React · TypeScript"),
        ((1784, 628, 2768, 848), "BI, ENGINEERING & PRACTICE", "Power BI · SQL · Algorithms", "2-Day Power BI Course · 24 LeetCode · Kaggle & Credly"),
    ]
    for box, *_ in cards:
        draw_liquid_glass(base, box, radius=40, theme=theme, blur_r=34)

    # Bottom subtle focus pill on left
    draw_liquid_glass(base, (112, 764, 1280, 848), radius=42, theme=theme, blur_r=26)

    d = ImageDraw.Draw(base)
    fg = (237, 244, 250, 255) if theme == "dark" else (35, 56, 74, 255)
    sub = (188, 206, 222, 245) if theme == "dark" else (58, 82, 103, 255)
    muted = (146, 169, 189, 235) if theme == "dark" else (84, 109, 131, 245)
    accent = (162, 199, 226, 255) if theme == "dark" else (52, 94, 124, 255)

    draw_compass_mark(d, 166, 105, 50, theme)
    d.text((216, 86), "KRUSHIL MODI", font=load_font("bold", 28), fill=accent)
    d.text((438, 87), "·   M.Sc. Big Data Analysis (2025–2027)   ·   Ahmedabad", font=load_font("regular", 27), fill=sub)

    d.text((116, 224), "DATA ANALYTICS  ·  ARTIFICIAL INTELLIGENCE  ·  SOFTWARE ENGINEERING", font=load_font("semi", 25), fill=accent)
    d.text((110, 272), "Krushil Modi", font=load_font("bold", 150), fill=fg)
    d.text((116, 464), "M.Sc. Big Data Analysis (St. Xavier's)   ·   B.C.A. (8.86 CGPA)", font=load_font("semi", 39), fill=sub)
    d.text((116, 540), "“Finding meaning in data. Engineering what comes next.”", font=load_font("italic", 36), fill=accent)

    dot_c = (52, 211, 153, 255) if theme == "dark" else (5, 150, 105, 255)
    d.ellipse((152, 797, 170, 815), fill=dot_c)
    d.text((194, 787), "Open to Data Analytics, AI / ML & Software Engineering Internships", font=load_font("regular", 28), fill=sub)

    f_ck = load_font("semi", 23)
    f_ct = load_font("bold", 38)
    f_cd = load_font("regular", 27)
    for (x1, y1, _, _), k, t, desc in cards:
        px = x1 + 48
        d.text((px, y1 + 34), k, font=f_ck, fill=accent)
        d.text((px, y1 + 76), t, font=f_ct, fill=fg)
        d.text((px, y1 + 140), desc, font=f_cd, fill=muted)

    out = base.resize((1440, 480), Image.Resampling.LANCZOS).convert("RGB")
    dest = HERO_DIR / f"hero-{theme}.png"
    out.save(dest, format="PNG", optimize=True)
    print(f"Generated {dest.relative_to(ROOT)}: {dest.stat().st_size // 1024} KB")


def build_footer(theme: str):
    W, H = 2880, 320
    base = cover_resize(Image.open(WALLPAPERS[theme]), W, H, anchor_y=0.90)
    draw_liquid_glass(base, (360, 62, 2520, 258), radius=50, theme=theme, blur_r=30)

    d = ImageDraw.Draw(base)
    fg = (237, 244, 250, 255) if theme == "dark" else (35, 56, 74, 255)
    muted = (165, 184, 202, 240) if theme == "dark" else (76, 100, 122, 245)
    accent = (162, 199, 226, 255) if theme == "dark" else (52, 94, 124, 255)

    draw_compass_mark(d, 476, 160, 66, theme)
    d.text((544, 110), "Krushil Modi", font=load_font("bold", 42), fill=fg)
    d.text((544, 170), "Finding meaning in data. Engineering what comes next.   ·   Ahmedabad, India", font=load_font("regular", 28), fill=muted)
    d.text((2440, 160), "krushilmodi.netlify.app", font=load_font("semi", 28), fill=accent, anchor="rm")

    out = base.resize((1440, 160), Image.Resampling.LANCZOS).convert("RGB")
    dest = HERO_DIR / f"footer-{theme}.png"
    out.save(dest, format="PNG", optimize=True)
    print(f"Generated {dest.relative_to(ROOT)}: {dest.stat().st_size // 1024} KB")


def nav_glyph(slug: str, stroke: str, accent: str) -> str:
    glyphs = {
        "home": f'<path d="M16 21V14H22V21M12 15L19 9L26 15" fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
        "analytics": f'<rect x="12" y="16" width="3.5" height="6" rx="1" fill="{accent}"/><rect x="17.5" y="12" width="3.5" height="10" rx="1" fill="{stroke}" fill-opacity="0.75"/><rect x="23" y="9.5" width="3.5" height="12.5" rx="1" fill="{accent}" fill-opacity="0.85"/>',
        "aiml": f'<circle cx="15" cy="18" r="2.2" fill="{accent}"/><circle cx="23" cy="13" r="2" fill="{stroke}"/><circle cx="23" cy="21" r="2" fill="{accent}"/><path d="M17 17L21 14M17 19L21 20.5" stroke="{stroke}" stroke-width="1.4" stroke-opacity="0.65"/>',
        "projects": f'<rect x="12" y="10" width="14" height="12" rx="3" fill="none" stroke="{stroke}" stroke-width="1.6"/><path d="M12 14.5H26" stroke="{accent}" stroke-width="1.5"/>',
        "skills": f'<path d="M15 13L11.5 16.5L15 20M23 13L26.5 16.5L23 20M20 11.5L18 21.5" fill="none" stroke="{accent}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>',
        "education": f'<path d="M12 15L19 11L26 15L19 19Z" fill="none" stroke="{accent}" stroke-width="1.6" stroke-linejoin="round"/><path d="M15 17V21.5C17 23 21 23 23 21.5V17" fill="none" stroke="{stroke}" stroke-width="1.5"/>',
        "activity": f'<path d="M11.5 19L15.5 15L19 17.5L23 11.5L26.5 14" fill="none" stroke="{accent}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>',
        "connect": f'<rect x="12" y="11" width="14" height="11" rx="2.5" fill="none" stroke="{stroke}" stroke-width="1.6"/><path d="M12.5 12L19 17L25.5 12" fill="none" stroke="{accent}" stroke-width="1.6" stroke-linecap="round"/>',
    }
    return glyphs[slug]


def build_navigation_and_ctas():
    nav_items = [
        ("home", "Home", 104),
        ("analytics", "Data Analytics", 150),
        ("aiml", "AI &amp; ML", 118),
        ("projects", "Projects", 118),
        ("skills", "Technical Skills", 154),
        ("education", "Education", 128),
        ("activity", "GitHub Activity", 156),
        ("connect", "Connect", 118),
    ]

    themes = {
        "dark": {
            "fill1": "#131D2B", "fill2": "#1A283A", "stroke": "#A2C7E2", "str_op": "0.26",
            "text": "#EDF4FA", "accent": "#A2C7E2", "primary_bg1": "#A2C7E2", "primary_bg2": "#83B0D1",
            "primary_text": "#080C12", "btn_sec1": "#192637", "btn_sec2": "#24364C",
        },
        "light": {
            "fill1": "#FFFFFF", "fill2": "#EAF0F7", "stroke": "#7299B5", "str_op": "0.34",
            "text": "#23384A", "accent": "#3D6C8E", "primary_bg1": "#23384A", "primary_bg2": "#344A5F",
            "primary_text": "#F5F7FA", "btn_sec1": "#FFFFFF", "btn_sec2": "#E3EAF1",
        },
    }

    for slug, label, width in nav_items:
        for theme, c in themes.items():
            svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="34" viewBox="0 0 {width} 34" role="img" aria-label="{label}">
  <defs>
    <linearGradient id="np-{slug}-{theme}" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{c['fill2']}"/>
      <stop offset="100%" stop-color="{c['fill1']}"/>
    </linearGradient>
  </defs>
  <rect x="0.8" y="0.8" width="{width - 1.6}" height="32.4" rx="16.2" fill="url(#np-{slug}-{theme})" stroke="{c['stroke']}" stroke-opacity="{c['str_op']}" stroke-width="1"/>
  {nav_glyph(slug, c['text'], c['accent'])}
  <text x="34" y="21.5" fill="{c['text']}" font-family="{SVG_FONT}" font-size="12.5" font-weight="600">{label}</text>
</svg>
"""
            (UI_DIR / f"nav-{slug}-{theme}.svg").write_text(svg.strip() + "\n", encoding="utf-8")

    # Action CTAs: Primary highlighted (Portfolio & Resume) + Restrained Secondary (LinkedIn, LeetCode, Email)
    ctas = [
        ("portfolio", "Explore Portfolio ↗", 214, 42, True, '<circle cx="24" cy="21" r="7.5" fill="none" stroke="{ic}" stroke-width="1.7"/><path d="M16.5 21H31.5M24 13.5C26.5 16.5 26.5 25.5 24 28.5M24 13.5C21.5 16.5 21.5 25.5 24 28.5" fill="none" stroke="{ic}" stroke-width="1.3"/>'),
        ("resume", "View Resume (PDF) ↗", 214, 42, True, '<rect x="17" y="13" width="13" height="16" rx="2.5" fill="none" stroke="{ic}" stroke-width="1.7"/><path d="M20.5 18.5H26.5M20.5 22.5H26.5M20.5 26H24.5" stroke="{ic}" stroke-width="1.5" stroke-linecap="round"/>'),
        ("linkedin", "LinkedIn ↗", 148, 38, False, '<rect x="15" y="12.5" width="14" height="14" rx="3" fill="none" stroke="{ic}" stroke-width="1.6"/><path d="M19 18V23M19 15.8V16M22.5 23V19.6C22.5 18.3 25 18.3 25 19.6V23" fill="none" stroke="{ic}" stroke-width="1.6" stroke-linecap="round"/>'),
        ("leetcode", "LeetCode · 24 Solved", 192, 38, False, '<path d="M21.5 13L16 19.5L21.5 26M23.5 23.5H27.5" fill="none" stroke="{ic}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'),
        ("email", "Email Krushil", 156, 38, False, '<rect x="14.5" y="13" width="15" height="12" rx="2.5" fill="none" stroke="{ic}" stroke-width="1.6"/><path d="M15 14.5L22 20L29 14.5" fill="none" stroke="{ic}" stroke-width="1.6" stroke-linecap="round"/>'),
    ]

    for slug, label, w, h, primary, glyph in ctas:
        for theme, c in themes.items():
            bg1 = c["primary_bg1"] if primary else c["btn_sec1"]
            bg2 = c["primary_bg2"] if primary else c["btn_sec2"]
            tx = c["primary_text"] if primary else c["text"]
            ic = c["primary_text"] if primary else c["accent"]
            rx = h / 2
            ty = h / 2 + 4.5
            fs = 13.5 if primary else 12.5
            svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">
  <defs>
    <linearGradient id="cta-{slug}-{theme}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{bg1}"/>
      <stop offset="100%" stop-color="{bg2}"/>
    </linearGradient>
  </defs>
  <rect x="0.8" y="0.8" width="{w - 1.6}" height="{h - 1.6}" rx="{rx:.1f}" fill="url(#cta-{slug}-{theme})" stroke="{c['stroke']}" stroke-opacity="{'0.55' if primary else c['str_op']}" stroke-width="1"/>
  {glyph.format(ic=ic)}
  <text x="39" y="{ty:.1f}" fill="{tx}" font-family="{SVG_FONT}" font-size="{fs}" font-weight="{'700' if primary else '600'}">{label}</text>
</svg>
"""
            (UI_DIR / f"cta-{slug}-{theme}.svg").write_text(svg.strip() + "\n", encoding="utf-8")


def build_section_headers():
    sections = [
        ("data-analytics", "01 · DATA ANALYTICS &amp; RESEARCH", "Flagship Spatial Heatmap Modeling · Multivariate Survey Study"),
        ("ai-ml", "02 · ARTIFICIAL INTELLIGENCE &amp; ML", "Applied Risk Scoring · Deployed Classification Pipeline"),
        ("projects", "03 · SOFTWARE ENGINEERING", "Full-Stack TypeScript, React &amp; Python Implementations"),
        ("skills", "04 · TECHNICAL ECOSYSTEM", "Applied Capabilities vs. Academic Study &amp; BI"),
        ("education", "05 · EDUCATION &amp; DEVELOPMENT", "M.Sc. Big Data Analysis · B.C.A. (8.86 CGPA) · Power BI · Credentials"),
        ("activity", "06 · GITHUB &amp; LEETCODE TELEMETRY", "Contribution Calendar · Verified Achievements · Language Mix"),
    ]
    themes = {
        "dark": {"bg1": "#0D1520", "bg2": "#152130", "stroke": "#A2C7E2", "op": "0.22", "t": "#EDF4FA", "s": "#9FB4C7", "a": "#A2C7E2", "pill": "#1C2936"},
        "light": {"bg1": "#F8FAFD", "bg2": "#EAF0F7", "stroke": "#7299B5", "op": "0.30", "t": "#23384A", "s": "#567086", "a": "#345E7D", "pill": "#DDE7F2"},
    }
    for slug, title, sub in sections:
        for theme, c in themes.items():
            svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="62" viewBox="0 0 1200 62" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="sb-{slug}-{theme}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{c['bg1']}"/>
      <stop offset="100%" stop-color="{c['bg2']}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="60" rx="16" fill="url(#sb-{slug}-{theme})" stroke="{c['stroke']}" stroke-opacity="{c['op']}" stroke-width="1"/>
  <rect x="16" y="16" width="6" height="30" rx="3" fill="{c['a']}"/>
  <text x="34" y="37" fill="{c['t']}" font-family="{SVG_FONT}" font-size="16" font-weight="700" letter-spacing="0.8">{title}</text>
  <text x="1174" y="36" text-anchor="end" fill="{c['s']}" font-family="{SVG_FONT}" font-size="13" font-weight="500">{sub}</text>
</svg>
"""
            (SEC_DIR / f"sec-{slug}-{theme}.svg").write_text(svg.strip() + "\n", encoding="utf-8")


def build_education_timeline():
    themes = {
        "dark": {
            "bg1": "#0A111A", "bg2": "#111923", "card": "#172230", "stroke": "#A2C7E2", "op": "0.22",
            "t": "#EDF4FA", "s": "#C5D4E2", "m": "#8FA6BA", "a": "#A2C7E2", "em": "#34D399", "chip": "#203042",
        },
        "light": {
            "bg1": "#F8FAFD", "bg2": "#EAEFF6", "card": "#FFFFFF", "stroke": "#7299B5", "op": "0.30",
            "t": "#23384A", "s": "#3E586E", "m": "#607B91", "a": "#345E7D", "em": "#059669", "chip": "#E3EAF1",
        },
    }
    for theme, c in themes.items():
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="275" viewBox="0 0 1200 275" role="img" aria-label="Academic Timeline and Learning Focus">
  <defs>
    <linearGradient id="edg-{theme}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{c['bg1']}"/>
      <stop offset="100%" stop-color="{c['bg2']}"/>
    </linearGradient>
  </defs>
  <rect x="1" y="1" width="1198" height="273" rx="20" fill="url(#edg-{theme})" stroke="{c['stroke']}" stroke-opacity="{c['op']}" stroke-width="1"/>

  <!-- Left: Clean Two-Step Academic Progression -->
  <line x1="46" y1="74" x2="46" y2="210" stroke="{c['a']}" stroke-opacity="0.45" stroke-width="2" stroke-dasharray="4 4"/>
  <circle cx="46" cy="74" r="6" fill="{c['em']}"/>
  <circle cx="46" cy="204" r="6" fill="{c['a']}"/>

  <rect x="68" y="24" width="520" height="106" rx="15" fill="{c['card']}" fill-opacity="0.92" stroke="{c['em']}" stroke-opacity="0.40"/>
  <text x="86" y="49" fill="{c['em']}" font-family="{SVG_MONO}" font-size="11" font-weight="600">2025 – 2027 · PURSUING</text>
  <text x="86" y="75" fill="{c['t']}" font-family="{SVG_FONT}" font-size="18" font-weight="700">M.Sc. in Big Data Analysis</text>
  <text x="86" y="96" fill="{c['s']}" font-family="{SVG_FONT}" font-size="13">St. Xavier's College (Autonomous), Ahmedabad</text>
  <text x="86" y="116" fill="{c['m']}" font-family="{SVG_FONT}" font-size="11.5">ML · Statistical Modelling · Big Data · Data Engineering · BI · Research</text>

  <rect x="68" y="146" width="520" height="106" rx="15" fill="{c['card']}" fill-opacity="0.92" stroke="{c['stroke']}" stroke-opacity="{c['op']}"/>
  <text x="86" y="171" fill="{c['a']}" font-family="{SVG_MONO}" font-size="11" font-weight="600">2022 – 2025 · CGPA: 8.86 / 10</text>
  <text x="86" y="197" fill="{c['t']}" font-family="{SVG_FONT}" font-size="18" font-weight="700">Bachelor of Computer Applications (BCA)</text>
  <text x="86" y="218" fill="{c['s']}" font-family="{SVG_FONT}" font-size="13">Indus University, Ahmedabad</text>
  <text x="86" y="238" fill="{c['m']}" font-family="{SVG_FONT}" font-size="11.5">Data Structures &amp; Algorithms · DBMS · OOP (Java/C++) · Web Systems</text>

  <!-- Right: Academic Study & Power BI Distinction -->
  <rect x="610" y="24" width="564" height="228" rx="16" fill="{c['card']}" fill-opacity="0.92" stroke="{c['stroke']}" stroke-opacity="{c['op']}"/>
  <text x="634" y="52" fill="{c['a']}" font-family="{SVG_MONO}" font-size="11" font-weight="600">ACADEMIC INTERESTS &amp; COURSEWORK (DISTINCT FROM SHIPPED BUILDS)</text>
  <text x="634" y="74" fill="{c['t']}" font-family="{SVG_FONT}" font-size="16" font-weight="700">Continuous Study &amp; Professional Development</text>

  <rect x="634" y="92" width="144" height="28" rx="8" fill="{c['chip']}"/><text x="706" y="110" text-anchor="middle" fill="{c['t']}" font-family="{SVG_FONT}" font-size="12" font-weight="600">Deep Learning</text>
  <rect x="786" y="92" width="110" height="28" rx="8" fill="{c['chip']}"/><text x="841" y="110" text-anchor="middle" fill="{c['t']}" font-family="{SVG_FONT}" font-size="12" font-weight="600">NLP · CV</text>
  <rect x="904" y="92" width="246" height="28" rx="8" fill="{c['chip']}"/><text x="1027" y="110" text-anchor="middle" fill="{c['t']}" font-family="{SVG_FONT}" font-size="12" font-weight="600">Time Series &amp; Econometrics</text>

  <rect x="634" y="128" width="182" height="28" rx="8" fill="{c['chip']}"/><text x="725" y="146" text-anchor="middle" fill="{c['t']}" font-family="{SVG_FONT}" font-size="12" font-weight="600">Reinforcement Learning</text>
  <rect x="824" y="128" width="154" height="28" rx="8" fill="{c['chip']}"/><text x="901" y="146" text-anchor="middle" fill="{c['t']}" font-family="{SVG_FONT}" font-size="12" font-weight="600">Statistical Modeling</text>
  <rect x="986" y="128" width="164" height="28" rx="8" fill="{c['chip']}"/><text x="1068" y="146" text-anchor="middle" fill="{c['t']}" font-family="{SVG_FONT}" font-size="12" font-weight="600">Software Architecture</text>

  <rect x="634" y="174" width="516" height="58" rx="12" fill="{c['bg1']}" fill-opacity="0.7" stroke="{c['a']}" stroke-opacity="0.32"/>
  <text x="652" y="197" fill="{c['a']}" font-family="{SVG_MONO}" font-size="11" font-weight="600">POWER BI COURSEWORK · COMPLETED</text>
  <text x="652" y="218" fill="{c['s']}" font-family="{SVG_FONT}" font-size="12">2-Day Power BI Course — BI modeling, interactive reporting &amp; visuals</text>
</svg>
"""
        (EDU_DIR / f"academic-journey-{theme}.svg").write_text(svg.strip() + "\n", encoding="utf-8")


def refresh_live_portfolio_shot():
    live_shot = Path(r"C:\Users\Aryan\.gemini\antigravity\brain\38c9bc11-0f09-4f4d-85f0-72df4684ac07\browser_evidence\174c095f-7062-407c-a7ca-a644a0d4da82\final_step_18.png")
    if live_shot.exists():
        im = Image.open(live_shot).convert("RGB").crop((0, 0, 1007, 608))
        dest = PROJ_DIR / "portfolio-live-ui.png"
        im.save(dest, format="PNG", optimize=True)
        print(f"Refreshed {dest.relative_to(ROOT)}: {im.size} ({dest.stat().st_size // 1024} KB)")
    uhm_map = Path(r"C:\Users\Aryan\.gemini\antigravity\brain\38c9bc11-0f09-4f4d-85f0-72df4684ac07\browser_evidence\eb6b60a1-ca8e-4107-a300-6df2859d45f3\final_step_20.png")
    if uhm_map.exists():
        im_raw = Image.open(uhm_map).convert("RGB")
        im_m = im_raw.crop((0, 146, min(1007, im_raw.width), im_raw.height))
        dest_m = PROJ_DIR / "uhm-hotspot-explorer.png"
        im_m.save(dest_m, format="PNG", optimize=True)
        print(f"Full-legend {dest_m.relative_to(ROOT)}: {im_m.size} ({dest_m.stat().st_size // 1024} KB)")


def main():
    for d in (HERO_DIR, UI_DIR, SEC_DIR, EDU_DIR, PROJ_DIR):
        d.mkdir(parents=True, exist_ok=True)
    for t in ("dark", "light"):
        build_hero(t)
        build_footer(t)
    build_navigation_and_ctas()
    build_section_headers()
    build_education_timeline()
    refresh_live_portfolio_shot()
    print("Generated all Obsidian Crystal & Pearl Crystal profile visuals cleanly.")


if __name__ == "__main__":
    main()
