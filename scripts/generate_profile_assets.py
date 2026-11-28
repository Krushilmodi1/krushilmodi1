"""Generate refined Obsidian Dark and Pearl Light hero and compact action badges for Krushilmodi1."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
HERO_DIR = ROOT / "assets" / "hero"
UI_DIR = ROOT / "assets" / "ui"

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
    """Clean 1280x340 editorial hero readable even on narrow mobile viewports."""
    W, H = 2560, 680  # Supersampled 2x -> 1280x340 final
    base = cover_resize(Image.open(WALLPAPERS[theme]), W, H, anchor_y=0.52)

    scrim = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(scrim)
    for col in range(W):
        frac = max(0.0, 1.0 - (col / (W * 0.78)))
        alpha = int((175 if theme == "dark" else 195) * (0.28 + 0.72 * (frac ** 1.25)))
        fill = (8, 12, 18, alpha) if theme == "dark" else (245, 247, 250, alpha)
        sd.line([(col, 0), (col, H)], fill=fill)
    base = Image.alpha_composite(base, scrim)

    d = ImageDraw.Draw(base)
    fg = (240, 245, 249, 255) if theme == "dark" else (20, 37, 50, 255)
    sub = (182, 202, 219, 250) if theme == "dark" else (58, 82, 102, 255)
    accent = (141, 185, 213, 255) if theme == "dark" else (56, 109, 148, 255)

    # Restrained corner hairlines (clean framing without tiny crammed cards)
    border_c = (141, 185, 213, 68) if theme == "dark" else (56, 109, 148, 65)
    d.rounded_rectangle((28, 28, W - 28, H - 28), radius=36, outline=border_c, width=3)

    px = 136
    d.text((px, 146), "DATA, INTELLIGENCE & ENGINEERING", font=load_font("semi", 32), fill=accent)
    d.text((px - 4, 210), "Krushil Modi", font=load_font("bold", 168), fill=fg)
    d.text((px, 434), "Finding meaning in data. Engineering what comes next.", font=load_font("italic", 46), fill=sub)

    out = base.resize((1280, 340), Image.Resampling.LANCZOS).convert("RGB")
    dest = HERO_DIR / f"hero-{theme}.png"
    out.save(dest, format="PNG", optimize=True)
    print(f"Generated {dest.relative_to(ROOT)}: {dest.stat().st_size // 1024} KB")


def build_compact_actions() -> None:
    """Compact 28px-tall crisp badges matching GitHub content rhythm without oversized pills."""
    themes = {
        "dark": {
            "pbg": "#8DB9D5", "ptx": "#080C12", "pbd": "#B8D5EA",
            "sbg": "#101821", "stx": "#F0F5F9", "sbd": "#344553", "sac": "#8DB9D5",
        },
        "light": {
            "pbg": "#26516D", "ptx": "#FFFFFF", "pbd": "#386D94",
            "sbg": "#FFFFFF", "stx": "#142532", "sbd": "#CAD7E1", "sac": "#386D94",
        },
    }
    specs = [
        ("portfolio", "Explore Portfolio ↗", 138, True),
        ("resume", "Resume PDF ↗", 116, True),
        ("linkedin", "LinkedIn", 84, False),
        ("leetcode", "LeetCode", 86, False),
        ("email", "Email", 68, False),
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


def main() -> None:
    HERO_DIR.mkdir(parents=True, exist_ok=True)
    UI_DIR.mkdir(parents=True, exist_ok=True)
    for t in ("dark", "light"):
        build_hero(t)
    build_compact_actions()
    print("Generated compact hero banners and 28px action controls.")


if __name__ == "__main__":
    main()
