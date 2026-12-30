#!/usr/bin/env python3
"""
Looseleaf On-Demand Asset & Engine Bundler (Zero Dependencies — Python 3 stdlib)
Part of fangao-taste-design v3.1 (Curated Theme #1: looseleaf, MIT License).

Examples:
  # Search icons / doodles / stickers / scenes / mascots by keyword
  python3 scripts/looseleaf_bundle.py --search audio
  python3 scripts/looseleaf_bundle.py --list scenes

  # Emit a lean, tree-shaken <style> + <script> payload for a standalone HTML page
  python3 scripts/looseleaf_bundle.py \
    --tiles linen,relief,slip,fibre,cloud \
    --fonts \
    --icons volume-2,mic,book-open,chevron-left,chevron-right,chevron-down,arrow-right,x,check,star \
    --doodles sparkle \
    --stickers stamp-approved \
    --scenes empty-no-results \
    --charts --widgets \
    --html-tags --out /tmp/looseleaf-embed.html
"""
from __future__ import annotations

import argparse
import base64
import json
import sys
from pathlib import Path
from typing import Any

SKILL_DIR = Path(__file__).resolve().parent.parent
ASSET_DIR = SKILL_DIR / "assets" / "looseleaf"
ART_DIR = ASSET_DIR / "art-data"
TILES_DIR = ASSET_DIR / "tiles"
FONTS_DIR = ASSET_DIR / "fonts"

ALL_TILES = ["linen", "relief", "slip", "fibre", "cloud", "mottle", "kraft"]
ART_CATS = ["icons", "doodles", "stickers", "scenes", "mascots"]


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def build_alias_reverse(aliases: dict[str, list[str]]) -> dict[str, str]:
    rev: dict[str, str] = {}
    for canonical, alts in aliases.items():
        for a in alts:
            rev[a.lower()] = canonical
    return rev


def cmd_search(query: str) -> int:
    q = query.strip().lower()
    cat = load_json(ART_DIR / "catalog.json")
    aliases = cat.get("aliases", {})
    hits = 0
    for kind in ART_CATS:
        items = cat.get(kind, {})
        matched = []
        for name, meta in items.items():
            tags = [t.lower() for t in meta.get("tags", [])]
            text = str(meta.get("text", "")).lower()
            alts = [a.lower() for a in aliases.get(name, [])] if kind == "icons" else []
            if q in name.lower() or any(q in t for t in tags) or q in text or any(q in a for a in alts):
                tag_str = ", ".join(meta.get("tags", [])[:5])
                extra = f" [accent:{meta['accent']}]" if meta.get("accent") else ""
                matched.append(f"  - {name}{extra}" + (f"  ({tag_str})" if tag_str else ""))
        if matched:
            print(f"[{kind}] ({len(matched)} matches):")
            print("\n".join(matched))
            hits += len(matched)
    if hits == 0:
        print(f"No matches for '{query}'. Try --list icons|doodles|stickers|scenes|mascots.")
    return 0


def cmd_list(kind: str) -> int:
    cat = load_json(ART_DIR / "catalog.json")
    kinds = ART_CATS if kind == "all" else [kind]
    for k in kinds:
        if k not in cat:
            print(f"Unknown category: {k}", file=sys.stderr)
            return 1
        names = sorted(cat[k].keys())
        print(f"[{k}] ({len(names)} items):")
        print("  " + ", ".join(names))
    return 0


def parse_csv(val: str | None) -> list[str]:
    if not val:
        return []
    return [x.strip() for x in val.split(",") if x.strip()]


def build_fonts_css() -> str:
    reg = base64.b64encode((FONTS_DIR / "KevinSans-Regular.woff2").read_bytes()).decode("ascii")
    bold = base64.b64encode((FONTS_DIR / "KevinSans-Bold.woff2").read_bytes()).decode("ascii")
    return "\n".join(
        [
            '@font-face{font-family:"Kevin Sans Hand";src:url("data:font/woff2;base64,' + reg + '") format("woff2");font-weight:400;font-style:normal;font-display:swap;}',
            '@font-face{font-family:"Kevin Sans Hand";src:url("data:font/woff2;base64,' + bold + '") format("woff2");font-weight:700;font-style:normal;font-display:swap;}',
            '@font-face{font-family:"Kevin Sans Type";src:url("data:font/woff2;base64,' + reg + '") format("woff2");font-weight:400;font-style:normal;size-adjust:84%;font-display:swap;}',
        ]
    )


def build_tokens_css() -> str:
    return """\
:root {
  --ll-desk: #a8c8bb; --ll-desk-deep: #93b4a7;
  --ll-paper: #f8f5ee; --ll-paper-shade: #ece6da; --ll-slip: #fbf8f1; --ll-card: #fbf6e9;
  --ll-graph: #f4f7ef; --ll-kraft: #dcc8a3; --ll-pad: #f8f2de; --ll-photo: #fffdf6;
  --ll-rule-blue: #8fb0d4; --ll-rule-red: #d9776a; --ll-check-rule: #7fa37c;
  --ll-sticky-yellow: #f7e38a; --ll-sticky-green: #cfe6a8; --ll-sticky-orange: #f7c08e; --ll-sticky-pink: #f6b8b0; --ll-sticky-blue: #bcd8f0;
  --ll-ink: #2a2420; --ll-ink-soft: #4a423b; --ll-ink-muted: #4a433c; --ll-ink-you: #2c4f9e;
  --ll-pencil: #6b6660; --ll-pencil-text: #5a554e; --ll-pencil-mark: #8e887f;
  --ll-red: #c2412d; --ll-green: #3b7a4b; --ll-marker: #df6b3c; --ll-orange-text: #a4502a;
  --ll-hi: #f8dc4c; --ll-hi-deep: #a87f0c; --ll-focus: #2c4f9e; --ll-selection-text: var(--ll-ink);
  --ll-tomato: #e8483a; --ll-tangerine: #f59a2f; --ll-lemon: #fbd63a; --ll-grass: #5db85c;
  --ll-teal: #2fb1a3; --ll-sky: #4aa8e8; --ll-grape: #8f6fd6; --ll-bubblegum: #f38bb8;
  --ll-tape: rgb(230 214 172 / 0.72); --ll-tape-edge: rgb(148 128 92 / 0.45);
  --ll-blend: multiply;
  --ll-shade: 58 44 30; --ll-hi-select: color-mix(in srgb, var(--ll-hi) 62%, transparent);
  --ll-line-soft: color-mix(in srgb, var(--ll-pencil-mark) 34%, transparent);
  --ll-shadow-k: 1; --ll-tilt-max: 2deg; --ll-misreg-k: 1; --ll-sheet-radius: 1px;
  --ll-shadow-hair:   0 1px 1.5px rgb(var(--ll-shade) / calc(0.16 * var(--ll-shadow-k)));
  --ll-shadow-slip:   0 1px 1px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k))), 0 4px 8px -3px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k)));
  --ll-shadow-card:   0 1px 1.5px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k))), 0 6px 11px -5px rgb(var(--ll-shade) / calc(0.24 * var(--ll-shadow-k)));
  --ll-shadow-paper:  0 1px 1.5px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k))), 0 2px 5px -1px rgb(var(--ll-shade) / calc(0.10 * var(--ll-shadow-k))), 0 12px 22px -8px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k)));
  --ll-shadow-sticky: 0 1px 1px rgb(var(--ll-shade) / calc(0.20 * var(--ll-shadow-k))), 0 9px 10px -7px rgb(var(--ll-shade) / calc(0.34 * var(--ll-shadow-k)));
  --ll-shadow-lift:   0 1px 1.5px rgb(var(--ll-shade) / calc(0.22 * var(--ll-shadow-k))), 0 10px 22px -6px rgb(var(--ll-shade) / calc(0.28 * var(--ll-shadow-k)));
  --ll-paper-light: linear-gradient(135deg, rgb(255 255 255 / 0.36), rgb(255 255 255 / 0) 42%, rgb(var(--ll-shade) / calc(0.032 * var(--ll-shadow-k))));
  --ll-desk-vignette: radial-gradient(ellipse 120% 100% at 50% 38%, transparent 54%, rgb(var(--ll-shade) / calc(0.08 * var(--ll-shadow-k))));
  --font-hand-ui: "Kevin Sans Hand", "YRDZST", "杨任东竹石体", "LXGW WenKai Screen", "LXGW WenKai", "Kaiti SC", "STKaiti", cursive, sans-serif;
  --font-script: "Kevin Sans Hand", "YRDZST", "杨任东竹石体", "LXGW WenKai Screen", "LXGW WenKai", "Kaiti SC", "STKaiti", cursive, serif;
  --font-body: "Kevin Sans Hand", "PingFang SC", "HarmonyOS Sans SC", "Hiragino Sans GB", -apple-system, sans-serif;
  --font-type: "Kevin Sans Type", "PingFang SC", ui-monospace, monospace;
  --motion: 1;
  --ll-dur-press: calc(90ms * var(--motion)); --ll-dur-hover: calc(120ms * var(--motion));
  --ll-dur-fade: calc(150ms * var(--motion)); --ll-dur-pop: calc(180ms * var(--motion));
  --ll-dur-sheet: calc(300ms * var(--motion)); --ll-dur-drop: calc(340ms * var(--motion));
  --ll-dur-toss: calc(440ms * var(--motion)); --ll-dur-draw: calc(320ms * var(--motion));
  --ll-ease-out: ease-out; --ll-ease-settle: cubic-bezier(0.2, 0.9, 0.25, 1.12); --ll-ease-pop: cubic-bezier(0.2, 0.9, 0.3, 1.15);
}
@media (prefers-reduced-motion: reduce) { :root { --motion: 0; } }
@keyframes ll-draw { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } }
.ll-draw { stroke-dasharray: 1; stroke-dashoffset: 0; animation: ll-draw var(--ll-dur-draw) var(--ll-ease-out) both; }
"""


def build_tiles_css(tile_names: list[str]) -> str:
    if not tile_names:
        return ""
    decls = []
    for name in tile_names:
        p = TILES_DIR / f"{name}.png"
        if not p.exists():
            raise FileNotFoundError(f"Unknown paper tile '{name}'. Available: {', '.join(ALL_TILES)}")
        b64 = base64.b64encode(p.read_bytes()).decode("ascii")
        decls.append(f'  --ll-tex-{name}: url("data:image/png;base64,{b64}");')
    return ":root {\n" + "\n".join(decls) + "\n}"


def main() -> int:
    ap = argparse.ArgumentParser(description="Looseleaf On-Demand Asset & Engine Bundler")
    ap.add_argument("--search", help="Search icons/doodles/stickers/scenes/mascots by keyword")
    ap.add_argument("--list", choices=ART_CATS + ["all"], help="List all names in a category")
    ap.add_argument("--tiles", default="linen,relief,slip,fibre,cloud", help="Comma-separated paper PNG tiles, 'all', or 'none'")
    ap.add_argument("--fonts", action="store_true", help="Embed Kevin Sans Regular & Bold woff2 @font-face CSS")
    ap.add_argument("--tokens", action="store_true", help="Embed complete verified Looseleaf T0-T3 :root CSS tokens (including --ll-photo and 8 stationery accents)")
    ap.add_argument("--no-core", action="store_true", help="Skip core-ink.js (not recommended unless only extracting CSS)")
    ap.add_argument("--icons", default="", help="Comma-separated icon names (aliases resolved automatically) or 'all'")
    ap.add_argument("--doodles", default="", help="Comma-separated doodle names or 'all'")
    ap.add_argument("--stickers", default="", help="Comma-separated sticker names or 'all'")
    ap.add_argument("--scenes", default="", help="Comma-separated scene names or 'all'")
    ap.add_argument("--mascots", default="", help="Comma-separated mascot pose names or 'all'")
    ap.add_argument("--art-engine", action="store_true", help="Force-include art-engine.js (auto-included when any art or --with-seals is requested)")
    ap.add_argument("--charts", action="store_true", help="Include charts-ink.js (hand-drawn XY/Pie/Radar/Gauge/Heat/Spark/Tally)")
    ap.add_argument("--widgets", action="store_true", help="Include widgets-ink.js (Confetti/Boil/Tally/MarginBracket/Arrow/Ribbon/Seal/Sketchpad)")
    ap.add_argument("--with-seals", action="store_true", help="Also include art-engine.js so LooseleafWidgets.sealSvg() works")
    ap.add_argument("--html-tags", action="store_true", help="Wrap CSS in <style> and JS in <script> tags")
    ap.add_argument("--json", action="store_true", help="Output JSON object {css, js, stats}")
    ap.add_argument("--out", help="Write output to file path instead of stdout")
    args = ap.parse_args()

    if args.search:
        return cmd_search(args.search)
    if args.list:
        return cmd_list(args.list)

    stats: dict[str, Any] = {}
    css_parts: list[str] = []
    js_parts: list[str] = []

    # 1. Fonts & Verified Tokens CSS
    if args.fonts:
        fcss = build_fonts_css()
        css_parts.append(fcss)
        stats["fonts_kb"] = round(len(fcss) / 1024, 1)
    if args.tokens:
        tkcss = build_tokens_css()
        css_parts.append(tkcss)
        stats["tokens_kb"] = round(len(tkcss) / 1024, 1)

    # 2. Paper Tiles CSS
    if args.tiles and args.tiles.lower() != "none":
        tile_list = ALL_TILES if args.tiles.lower() == "all" else parse_csv(args.tiles)
        tcss = build_tiles_css(tile_list)
        css_parts.append(tcss)
        stats["tiles"] = tile_list
        stats["tiles_kb"] = round(len(tcss) / 1024, 1)

    # 3. Cherry-pick Art Data (zero overhead tree-shaking!)
    catalog = load_json(ART_DIR / "catalog.json")
    alias_rev = build_alias_reverse(catalog.get("aliases", {}))
    picked_art: dict[str, dict[str, Any]] = {}
    missing: list[str] = []

    for kind in ART_CATS:
        raw_val = getattr(args, kind)
        if not raw_val:
            continue
        full_pack = load_json(ART_DIR / f"{kind}.json")
        if raw_val.strip().lower() == "all":
            picked_art[kind] = full_pack
        else:
            subset: dict[str, Any] = {}
            for req in parse_csv(raw_val):
                resolved = alias_rev.get(req.lower(), req.lower()) if kind == "icons" else req
                if resolved in full_pack:
                    subset[resolved] = full_pack[resolved]
                else:
                    missing.append(f"{kind}:{req}")
            if subset:
                picked_art[kind] = subset

    if missing:
        print(f"ERROR: Unknown Looseleaf art asset(s): {', '.join(missing)}", file=sys.stderr)
        print("Tip: Run `python3 scripts/looseleaf_bundle.py --search <keyword>` to find exact names.", file=sys.stderr)
        return 1

    # 3b. Auto-resolve composite dependencies referenced inside requested scenes!
    if picked_art.get("scenes"):
        dep_packs = {
            "icon": ("icons", load_json(ART_DIR / "icons.json")),
            "doodle": ("doodles", load_json(ART_DIR / "doodles.json")),
            "sticker": ("stickers", load_json(ART_DIR / "stickers.json")),
            "mascot": ("mascots", load_json(ART_DIR / "mascots.json")),
            "mascot-prop": ("mascot-props", load_json(ART_DIR / "mascot-props.json")),
        }
        for sdef in picked_art["scenes"].values():
            for layer in sdef.get("layers", []):
                ref = str(layer.get("ref", ""))
                if ":" not in ref:
                    continue
                prefix, item_id = ref.split(":", 1)
                if prefix in dep_packs:
                    pack_key, full_pack = dep_packs[prefix]
                    resolved_id = alias_rev.get(item_id.lower(), item_id.lower()) if prefix == "icon" else item_id
                    if resolved_id in full_pack:
                        picked_art.setdefault(pack_key, {})[resolved_id] = full_pack[resolved_id]

    need_art_engine = bool(picked_art) or args.art_engine or args.with_seals

    # 4. Core Ink Engine
    if not args.no_core:
        core_js = (ASSET_DIR / "core-ink.js").read_text(encoding="utf-8")
        js_parts.append(core_js)
        stats["core_ink_kb"] = round(len(core_js) / 1024, 1)

    # 5. Art Engine + Cherry-Picked Art Data
    if need_art_engine:
        art_js = (ASSET_DIR / "art-engine.js").read_text(encoding="utf-8")
        js_parts.append(art_js)
        stats["art_engine_kb"] = round(len(art_js) / 1024, 1)
        if picked_art:
            payload = json.dumps(picked_art, ensure_ascii=False, separators=(",", ":"))
            reg_js = f"globalThis.LooseleafArt.register({payload});"
            js_parts.append(reg_js)
            stats["art_counts"] = {k: len(v) for k, v in picked_art.items()}
            stats["art_data_kb"] = round(len(reg_js) / 1024, 1)

    # 6. Hand-Drawn Charts Engine
    if args.charts:
        charts_js = (ASSET_DIR / "charts-ink.js").read_text(encoding="utf-8")
        js_parts.append(charts_js)
        stats["charts_ink_kb"] = round(len(charts_js) / 1024, 1)

    # 7. Playful Widgets Engine
    if args.widgets:
        widgets_js = (ASSET_DIR / "widgets-ink.js").read_text(encoding="utf-8")
        js_parts.append(widgets_js)
        stats["widgets_ink_kb"] = round(len(widgets_js) / 1024, 1)

    css_out = "\n".join(css_parts)
    js_out = "\n".join(js_parts)
    stats["total_kb"] = round((len(css_out) + len(js_out)) / 1024, 1)

    if args.json:
        text = json.dumps({"css": css_out, "js": js_out, "stats": stats}, ensure_ascii=False)
    elif args.html_tags:
        blocks = []
        if css_out:
            blocks.append(f"<style data-looseleaf-assets>\n{css_out}\n</style>")
        if js_out:
            blocks.append(f"<script data-looseleaf-engine>\n{js_out}\n</script>")
        text = "\n".join(blocks) + "\n"
    else:
        text = (css_out + "\n" if css_out else "") + js_out

    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"Wrote {args.out} ({stats['total_kb']} KB): {json.dumps(stats, ensure_ascii=False)}", file=sys.stderr)
    else:
        sys.stdout.write(text)
        print(f"[looseleaf_bundle] {json.dumps(stats, ensure_ascii=False)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
