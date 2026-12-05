"""Generate refined Obsidian Dark and Pearl Light hero, compact CTAs, and Data Engineering pipeline SVG."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
HERO_DIR = ROOT / "assets" / "hero"
UI_DIR = ROOT / "assets" / "ui"
DIAG_DIR = ROOT / "assets" / "diagrams"

ART = Path(r"C:\Users\Aryan\.gemini\antigravity\brain\38c9bc11-0f09-4f4d-85f0-72df4684ac07")
PORTFOLIO_BG = Path(r"C:\Users\Aryan\Desktop\portfolio\public\backgrounds")

WALLPAPERS = {
    "dark": ART / "midnight_landscape_1795783035889.jpg"
    if (ART / "midnight_landscape_1795783035889.jpg").exists()
    else PORTFOLIO_BG / "obsidian-1600.webp",
    "light": ART / "arctic_mist_1795783030932.jpg"
    if (ART / "arctic_mist_1795783030932.jpg").exists()
    else PORTFOLIO_BG / "pearl-1600.webp",
}

FONT_PATHS = {
    "bold": r"C:\Windows\Fonts\segoeuib.ttf",
    "semi": r"C:\Windows\Fonts\seguisb.ttf",
    "regular": r"C:\Windows\Fonts\segoeui.ttf",
    "italic": r"C:\Windows\Fonts\segoeuii.ttf",
}

SVG_FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def load_font(style: str, size: int) -> ImageFont.FreeTypeFont:
    p = Path(FONT_PATHS.get(style, FONT_PATHS["regular"]))
    return ImageFont.truetype(str(p if p.exists() else FONT_PATHS["regular"]), size=size)


def cover_resize(img: Image.Image, target_w: int, target_h: int, anchor_y: float = 0.50) -> Image.Image:
    sw, sh = img.size
    scale = max(target_w / sw, target_h / sh)
    nw, nh = int(round(sw * scale)), int(round(sh * scale))
    res = img.resize((nw, nh), Image.Resampling.LANCZOS)
    left = max(0, (nw - target_w) // 2)
    top = max(0, min(nh - target_h, int((nh - target_h) * anchor_y)))
    return res.crop((left, top, left + target_w, top + target_h)).convert("RGBA")


def build_hero(theme: str) -> None:
    """Clean 1280x320 editorial alpine hero banner readable on desktop & mobile."""
    W, H = 2560, 640
    base = cover_resize(Image.open(WALLPAPERS[theme]), W, H, anchor_y=0.52)

    scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scrim)
    for col in range(W):
        frac = max(0.0, 1.0 - (col / (W * 0.78)))
        alpha = int((175 if theme == "dark" else 198) * (0.28 + 0.72 * (frac ** 1.25)))
        fill = (8, 12, 18, alpha) if theme == "dark" else (245, 247, 250, alpha)
        sd.line([(col, 0), (col, H)], fill=fill)
    base = Image.alpha_composite(base, scrim)

    d = ImageDraw.Draw(base)
    fg = (240, 245, 249, 255) if theme == "dark" else (20, 37, 50, 255)
    sub = (182, 202, 219, 250) if theme == "dark" else (58, 82, 102, 255)
    accent = (141, 185, 213, 255) if theme == "dark" else (56, 109, 148, 255)
    border_c = (141, 185, 213, 68) if theme == "dark" else (56, 109, 148, 65)
    d.rounded_rectangle((28, 28, W - 28, H - 28), radius=34, outline=border_c, width=3)

    px = 136
    d.text((px, 124), "DATA ENGINEERING · DATA ANALYTICS · DATA SCIENCE · AI & ML", font=load_font("semi", 32), fill=accent)
    d.text((px - 4, 188), "Krushil Modi", font=load_font("bold", 168), fill=fg)
    d.text((px, 410), "Turning curiosity into knowledge, and knowledge into meaningful solutions.", font=load_font("italic", 40), fill=sub)

    out = base.resize((1280, 320), Image.Resampling.LANCZOS).convert("RGB")
    dest = HERO_DIR / f"hero-{theme}.png"
    out.save(dest, format="PNG", optimize=True)
    print(f"Generated {dest.relative_to(ROOT)}: {dest.stat().st_size // 1024} KB")


def build_compact_actions() -> None:
    """Compact 28px-tall crisp badges preventing oversized pills or underline artifacts."""
    themes = {
        "dark": {"pbg": "#8DB9D5", "ptx": "#080C12", "pbd": "#B8D5EA", "sbg": "#101821", "stx": "#F0F5F9", "sbd": "#344553"},
        "light": {"pbg": "#26516D", "ptx": "#FFFFFF", "pbd": "#386D94", "sbg": "#FFFFFF", "stx": "#142532", "sbd": "#CAD7E1"},
    }
    specs = [
        ("portfolio", "Portfolio ↗", 104, True),
        ("resume", "Resume PDF ↗", 116, True),
        ("ai", "Meet Milo ↗", 104, False),
        ("linkedin", "LinkedIn", 80, False),
        ("leetcode", "LeetCode", 84, False),
        ("email", "Email", 66, False),
    ]
    H = 28
    for slug, label, w, primary in specs:
        for theme, c in themes.items():
            bg = c["pbg"] if primary else c["sbg"]
            tx = c["ptx"] if primary else c["stx"]
            bd = c["pbd"] if primary else c["sbd"]
            svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{H}" viewBox="0 0 {w} {H}" role="img" aria-label="{label}">
  <rect x="0.6" y="0.6" width="{w - 1.2}" height="{H - 1.2}" rx="7" fill="{bg}" stroke="{bd}" stroke-width="1"/>
  <text x="{w / 2:.1f}" y="18.2" text-anchor="middle" fill="{tx}" font-family="{SVG_FONT}" font-size="12" font-weight="{'700' if primary else '600'}">{label}</text>
</svg>
"""
            (UI_DIR / f"cta-{slug}-{theme}.svg").write_text(svg.strip() + "\n", encoding="utf-8")


def build_pipeline_diagram() -> None:
    """High-readability 1080x148 ETL pipeline SVG without tiny text or wasted margins."""
    DIAG_DIR.mkdir(parents=True, exist_ok=True)
    stages = [
        ("01 INGEST", "Grid &amp; Survey", "1,661 cells / 207 rows"),
        ("02 VALIDATE", "Schema &amp; Bounds", "0 dupes / 0 nulls"),
        ("03 NORMALIZE", "3 SQLite Tables", "FK + CHECK rules"),
        ("04 TEST", "Unittest Suite", "5 / 5 assertions pass"),
        ("05 DELIVER", "Live Dashboards", "Chart.js + Leaflet"),
    ]
    themes = {
        "dark": {"bg": "#0A1018", "card": "#121E2B", "bd": "#344553", "ac": "#8DB9D5", "tx": "#F0F5F9", "sec": "#A8B7C5"},
        "light": {"bg": "#F5F7FA", "card": "#FFFFFF", "bd": "#CAD7E1", "ac": "#386D94", "tx": "#142532", "sec": "#536778"},
    }
    for theme, c in themes.items():
        nodes = []
        for idx, (step, title, sub) in enumerate(stages):
            x = 20 + idx * 212
            nodes.append(
                f'<rect x="{x}" y="22" width="192" height="104" rx="14" fill="{c["card"]}" stroke="{c["bd"]}" stroke-width="1.2"/>'
                f'<text x="{x + 16}" y="47" fill="{c["ac"]}" font-family="{SVG_FONT}" font-size="12" font-weight="700">{step}</text>'
                f'<text x="{x + 16}" y="74" fill="{c["tx"]}" font-family="{SVG_FONT}" font-size="16" font-weight="700">{title}</text>'
                f'<text x="{x + 16}" y="99" fill="{c["sec"]}" font-family="{SVG_FONT}" font-size="12.5" font-weight="500">{sub}</text>'
            )
            if idx < len(stages) - 1:
                ax = x + 194
                nodes.append(f'<path d="M{ax} 74 L{ax + 14} 74 M{ax + 9} 69 L{ax + 14} 74 L{ax + 9} 79" fill="none" stroke="{c["ac"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')
        svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="148" viewBox="0 0 1080 148" role="img" aria-label="Python and SQLite Data Engineering Pipeline Diagram">
  <rect x="1" y="1" width="1078" height="146" rx="18" fill="{c['bg']}" stroke="{c['bd']}" stroke-width="1"/>
  {''.join(nodes)}
</svg>
"""
        (DIAG_DIR / f"etl-pipeline-{theme}.svg").write_text(svg.strip() + "\n", encoding="utf-8")
    print("Generated readable ETL pipeline diagrams (dark & light).")


def main() -> None:
    HERO_DIR.mkdir(parents=True, exist_ok=True)
    UI_DIR.mkdir(parents=True, exist_ok=True)
    for t in ("dark", "light"):
        build_hero(t)
    build_compact_actions()
    build_pipeline_diagram()


if __name__ == "__main__":
    main()
