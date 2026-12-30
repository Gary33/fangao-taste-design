#!/usr/bin/env python3
"""
Fangao Taste Design v3.2 — Curated Theme CSS Bundler (Zero Dependencies — Python 3 stdlib)
Emits self-contained CSS (shared mobile ergonomics base + one or all curated themes).

Usage:
  python3 scripts/theme_bundle.py --list
  python3 scripts/theme_bundle.py --theme sunny-giggle
  python3 scripts/theme_bundle.py --theme storybook-meadow --out /tmp/theme.css
  python3 scripts/theme_bundle.py --all --wrap-style
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
THEMES_DIR = SKILL_DIR / "assets" / "themes"
CURATED_CSS_THEMES = [
    ("sunny-giggle", "温暖儿童 · 暖阳童趣绘本"),
    ("storybook-meadow", "缤纷多彩 · 水彩绘本花园"),
    ("mint-breeze", "蓝绿清爽 · 晴空薄荷极简"),
    ("dreamy-forest", "梦幻森林 · 奶油糖果绘本森林"),
]


def build_css(selected: list[str], include_base: bool = True) -> str:
    parts: list[str] = []
    if include_base:
        base_file = THEMES_DIR / "base-ergonomics.css"
        if not base_file.exists():
            raise FileNotFoundError(f"Missing base stylesheet: {base_file}")
        parts.append(base_file.read_text(encoding="utf-8").strip())

    valid_slugs = {s for s, _ in CURATED_CSS_THEMES}
    for slug in selected:
        if slug == "looseleaf":
            raise ValueError("For 'looseleaf', use scripts/looseleaf_bundle.py to bundle paper tiles, fonts, and real ink engines.")
        if slug not in valid_slugs:
            raise ValueError(f"Unknown theme '{slug}'. Valid options: {', '.join(sorted(valid_slugs))}")
        f = THEMES_DIR / f"{slug}.css"
        parts.append(f.read_text(encoding="utf-8").strip())

    return "\n\n".join(parts) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Fangao Taste Design Curated Theme CSS Bundler")
    ap.add_argument("--list", action="store_true", help="List available curated themes")
    ap.add_argument("--theme", action="append", default=[], help="Theme slug to include (repeatable)")
    ap.add_argument("--all", action="store_true", help="Include all 4 CSS themes (for theme-switcher pages)")
    ap.add_argument("--no-base", action="store_true", help="Omit shared base-ergonomics.css")
    ap.add_argument("--wrap-style", action="store_true", help="Wrap output in <style data-fangao-theme>...</style>")
    ap.add_argument("--out", help="Optional output file path")
    args = ap.parse_args()

    if args.list:
        print("Curated Themes in Fangao Taste Design v3.2:")
        print("  - looseleaf          手写纸质感 (use scripts/looseleaf_bundle.py)")
        for slug, label in CURATED_CSS_THEMES:
            print(f"  - {slug:18s} {label}")
        return 0

    selected = [s for s, _ in CURATED_CSS_THEMES] if args.all else args.theme
    if not selected:
        ap.error("Specify --theme <slug>, --all, or --list")

    css = build_css(selected, include_base=not args.no_base)
    if args.wrap_style:
        css = f'<style data-fangao-theme="{",".join(selected)}">\n{css}</style>\n'

    if args.out:
        out_path = Path(args.out).expanduser().resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(css, encoding="utf-8")
        print(f"Wrote {out_path} ({round(len(css.encode('utf-8'))/1024, 1)} KB)")
    else:
        sys.stdout.write(css)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
