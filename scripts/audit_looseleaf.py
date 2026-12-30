#!/usr/bin/env python3
"""
Looseleaf & Fangao Taste Design Automated QA Auditor (Zero Dependencies — Python 3 stdlib)
Checks House Rules, WCAG 2.1 contrast ratios (against scripts/contrast-pairs.json),
mobile-first ergonomic locks, anti-generic slop bans, defensive-copy bans, and JS syntax.

Usage:
  python3 scripts/audit_looseleaf.py path/to/page.html
  python3 scripts/audit_looseleaf.py path/to/page.html --strict
  python3 scripts/audit_looseleaf.py path/to/page.html --json
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
CONTRAST_FILE = SCRIPT_DIR / "contrast-pairs.json"

EMOJI_RE = re.compile(
    "[\U0001F300-\U0001F64F\U0001F680-\U0001F6FF\U0001F900-\U0001FAFF\u2600-\u26FF\u2700-\u27BF]"
)
DEFENSIVE_PHRASES = [
    "以下内容仅供参考",
    "仅供参考",
    "如有疑问请联系",
    "温馨提示",
    "请放心使用",
    "欢迎来到",
    "点击下方按钮开始",
]


def srgb_to_lin(c: float) -> float:
    c /= 255.0
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def rel_luminance(rgb: tuple[float, float, float]) -> float:
    return 0.2126 * srgb_to_lin(rgb[0]) + 0.7152 * srgb_to_lin(rgb[1]) + 0.0722 * srgb_to_lin(rgb[2])


def contrast_ratio(c1: tuple[float, float, float], c2: tuple[float, float, float]) -> float:
    l1, l2 = rel_luminance(c1), rel_luminance(c2)
    hi, lo = (l1, l2) if l1 >= l2 else (l2, l1)
    return (hi + 0.05) / (lo + 0.05)


def composite(fg: tuple[float, float, float, float], bg: tuple[float, float, float]) -> tuple[float, float, float]:
    a = fg[3]
    return (fg[0] * a + bg[0] * (1 - a), fg[1] * a + bg[1] * (1 - a), fg[2] * a + bg[2] * (1 - a))


def parse_color(val: str, vars_map: dict[str, str], depth: int = 0) -> tuple[float, float, float, float] | None:
    if depth > 8 or not val:
        return None
    s = val.strip()
    m_var = re.match(r"^var\(\s*(--[\w-]+)(?:\s*,\s*([^)]+))?\)$", s)
    if m_var:
        key, fb = m_var.group(1), m_var.group(2)
        if key in vars_map:
            return parse_color(vars_map[key], vars_map, depth + 1)
        return parse_color(fb, vars_map, depth + 1) if fb else None

    m_hex = re.match(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$", s)
    if m_hex:
        h = m_hex.group(1)
        if len(h) == 3:
            h = "".join(ch * 2 for ch in h)
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0)

    m_rgb = re.match(r"^rgba?\(\s*([\d.]+)[,\s]+([\d.]+)[,\s]+([\d.]+)(?:\s*[,/]\s*([\d.]+%?))?\s*\)$", s)
    if m_rgb:
        r, g, b = float(m_rgb.group(1)), float(m_rgb.group(2)), float(m_rgb.group(3))
        a_s = m_rgb.group(4)
        a = 1.0 if not a_s else (float(a_s[:-1]) / 100.0 if a_s.endswith("%") else float(a_s))
        return (r, g, b, a)

    m_mix = re.match(r"^color-mix\(\s*in\s+srgb\s*,\s*([^,]+?)\s+([\d.]+)%\s*,\s*transparent\s*\)$", s)
    if m_mix:
        base = parse_color(m_mix.group(1), vars_map, depth + 1)
        pct = float(m_mix.group(2)) / 100.0
        if base:
            return (base[0], base[1], base[2], base[3] * pct)
    return None


def extract_css_vars(css: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for m in re.finditer(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;{}]+);", css):
        k, v = m.group(1).strip(), m.group(2).strip()
        if not v.startswith("url("):
            out[k] = v
    return out


def strip_js_comments(js: str) -> str:
    js = re.sub(r"/\*.*?\*/", "", js, flags=re.S)
    js = re.sub(r"(?m)//[^\n]*$", "", js)
    return js


def audit_html(html_path: Path) -> dict[str, Any]:
    raw = html_path.read_text(encoding="utf-8")
    styles = re.findall(r"<style[^>]*>(.*?)</style>", raw, flags=re.S | re.I)
    css_all = "\n".join(styles)
    css_no_b64 = re.sub(r"data:[^\"')]+", "", css_all)

    scripts_all = list(re.finditer(r"<script([^>]*)>(.*?)</script>", raw, flags=re.S | re.I))
    user_js_parts: list[str] = []
    all_js_parts: list[str] = []
    for m in scripts_all:
        attrs, body = m.group(1), m.group(2)
        all_js_parts.append(body)
        if "data-looseleaf-engine" not in attrs:
            user_js_parts.append(body)
    user_js = "\n".join(user_js_parts)

    # Strip styles & scripts for visible HTML text inspection
    body_html = re.sub(r"<style[^>]*>.*?</style>", "", raw, flags=re.S | re.I)
    body_html = re.sub(r"<script[^>]*>.*?</script>", "", body_html, flags=re.S | re.I)
    visible_text = re.sub(r"<[^>]+>", " ", body_html)

    errors: list[str] = []
    warnings: list[str] = []
    passes: list[str] = []

    # 1. Zero Emoji (visible HTML + user JS UI strings)
    emojis = sorted(set(EMOJI_RE.findall(visible_text) + EMOJI_RE.findall(strip_js_comments(user_js))))
    if emojis:
        errors.append(f"Emoji detected ({len(emojis)}): {''.join(emojis[:10])} — use LooseleafArt icons/doodles/stickers instead")
    else:
        passes.append("Zero Emoji")

    # 2. Zero pure black #000 / #000000 in CSS
    pure_blacks = re.findall(r"#(?:000000|000)(?![0-9a-fA-F])", css_no_b64)
    if pure_blacks:
        errors.append(f"Pure black detected in CSS ({len(pure_blacks)} occurrences) — use --ll-ink (#2a2420)")
    else:
        passes.append("Zero pure black (#000)")

    # 3. Zero Inter font
    if re.search(r"\bInter\b", css_no_b64):
        errors.append("Forbidden generic font 'Inter' found in CSS")
    else:
        passes.append("Zero Inter font")

    # 4. Zero 100vh
    if re.search(r"\b100vh\b", css_no_b64):
        errors.append("Raw '100vh' found in CSS — use 100dvh / svh for mobile safety")
    else:
        passes.append("Mobile viewport units (0 raw 100vh)")

    # 5. Zero runtime feTurbulence / feGaussianBlur
    if re.search(r"feTurbulence|feGaussianBlur", raw, flags=re.I):
        errors.append("Runtime SVG filter feTurbulence/feGaussianBlur detected — use baked PNG textures")
    else:
        passes.append("Zero runtime feTurbulence/feGaussianBlur")

    # 6. Zero unseeded Math.random() in user JS
    clean_user_js = strip_js_comments(user_js)
    # Also strip inlined Looseleaf bundles if author pasted them inside the same <script>
    clean_user_js_nolip = re.sub(r"/\* Looseleaf Hand-Drawn Ink Engine.*?\}\)\(\);", "", clean_user_js, flags=re.S)
    if "Math.random(" in clean_user_js_nolip:
        errors.append("Unseeded Math.random() detected in page script — use LooseleafInk.rng(seed)")
    else:
        passes.append("Deterministic seeded PRNG (0 Math.random)")

    # 7. Paper border-radius guard (flag >= 12px on paper/sheet/card/slip selectors)
    bad_radii: list[str] = []
    for block in re.finditer(r"([^{}]+)\{([^{}]+)\}", css_no_b64):
        sel, body = block.group(1).strip(), block.group(2)
        if re.search(r"(?:paper|sheet|card|slip|console|dialog|stage-node|kpi|cal-slip|checkin)", sel, flags=re.I) and not re.search(r"(?:thumb|dot|avatar|pill|switch|badge|circle)", sel, flags=re.I):
            for rm in re.finditer(r"border-radius\s*:\s*([^;]+);", body):
                nums = [float(x) for x in re.findall(r"(\d+(?:\.\d+)?)px", rm.group(1))]
                if any(n >= 12 for n in nums):
                    bad_radii.append(f"{sel[:40]} -> border-radius: {rm.group(1).strip()}")
    if bad_radii:
        errors.append("Plastic large border-radius (>=12px) on paper surface: " + "; ".join(bad_radii[:3]))
    else:
        passes.append("Authentic sharp paper radii (<12px)")

    # 8. Mobile viewport & Zero-drift button contract
    if re.search(r'<meta[^>]+name=["\']viewport["\']', raw, flags=re.I):
        passes.append("Mobile viewport meta present")
    else:
        errors.append("Missing <meta name='viewport'> tag")

    if "prefers-reduced-motion" in css_no_b64 or "--motion" in css_no_b64:
        passes.append("Motion accessibility switch (--motion / prefers-reduced-motion)")
    else:
        warnings.append("Missing --motion or @media (prefers-reduced-motion) guard")

    if "white-space: nowrap" in css_no_b64 or "white-space:nowrap" in css_no_b64:
        passes.append("Button zero-drift nowrap lock detected")
    else:
        warnings.append("No 'white-space: nowrap' found on buttons — check for button text wrap drift")

    # 9. Defensive copy scan
    found_defensive = [p for p in DEFENSIVE_PHRASES if p in visible_text]
    if found_defensive:
        warnings.append(f"Defensive copy detected: {', '.join(found_defensive)}")
    else:
        passes.append("Zero defensive fluff copy")

    # 10. Looseleaf Engine & Native Art Icon Check
    has_real_ink = ("LooseleafCore" in raw) or ("LooseleafInk" in raw)
    has_native_art = ("LooseleafArt" in raw) or ('data-ink="icon"' in raw)
    if has_real_ink:
        passes.append("Looseleaf ink engine integrated")
    else:
        warnings.append("Looseleaf ink engine (core-ink.js) not detected")
    if has_native_art:
        passes.append("Looseleaf native art/icons integrated")
    else:
        warnings.append("LooseleafArt native icons not detected — consider bundling via scripts/looseleaf_bundle.py --icons ...")

    # 11. WCAG 2.1 Contrast Verification on defined --ll-* tokens
    vars_map = extract_css_vars(css_no_b64)
    checked_pairs = 0
    contrast_fails: list[str] = []
    if CONTRAST_FILE.exists() and "--ll-ink" in vars_map and "--ll-paper" in vars_map:
        table = json.loads(CONTRAST_FILE.read_text(encoding="utf-8"))
        # Map semantic aliases for Looseleaf standalone tokens
        alias_map = {
            "foreground": "--ll-ink",
            "background": "--ll-desk",
            "card-foreground": "--ll-ink",
            "card": "--ll-paper",
            "popover-foreground": "--ll-ink",
            "popover": "--ll-slip",
            "primary-foreground": "--ll-ink",
            "primary": "--ll-marker",
            "secondary-foreground": "--ll-ink",
            "secondary": "--ll-hi",
            "destructive": "--ll-red",
            "ring": "--ll-focus",
            "muted": "--ll-paper-shade",
            "muted-foreground": "--ll-ink-muted" if "--ll-ink-muted" in vars_map else "--ll-ink-soft",
            "chart-1": "--ll-marker",
            "chart-2": "--ll-ink-you",
            "chart-3": "--ll-green",
            "chart-4": "--ll-hi-deep",
            "chart-5": "--ll-grape",
        }
        for pair in table.get("pairs", []):
            fg_k = alias_map.get(pair.get("fg", ""), pair.get("fg", ""))
            bg_k = alias_map.get(pair.get("bg", ""), pair.get("bg", ""))
            if fg_k not in vars_map or bg_k not in vars_map:
                continue
            fg_c = parse_color(vars_map[fg_k], vars_map)
            bg_c = parse_color(vars_map[bg_k], vars_map)
            if not fg_c or not bg_c:
                continue
            if bg_c[3] < 0.99 and pair.get("over") in vars_map:
                over_c = parse_color(vars_map[pair["over"]], vars_map)
                if over_c:
                    bg_rgb = composite(bg_c, (over_c[0], over_c[1], over_c[2]))
                else:
                    continue
            else:
                bg_rgb = (bg_c[0], bg_c[1], bg_c[2])
            fg_rgb = composite(fg_c, bg_rgb) if fg_c[3] < 0.99 else (fg_c[0], fg_c[1], fg_c[2])
            ratio = contrast_ratio(fg_rgb, bg_rgb)
            checked_pairs += 1
            if ratio < float(pair["min"]):
                msg = f"WCAG contrast {fg_k} on {bg_k} = {ratio:.2f}:1 < {pair['min']}:1 ({pair.get('purpose', '')})"
                if pair.get("level") == "warn":
                    warnings.append(msg)
                else:
                    contrast_fails.append(msg)
        if contrast_fails:
            errors.extend(contrast_fails)
        elif checked_pairs > 0:
            passes.append(f"WCAG contrast verified ({checked_pairs} Looseleaf token pairs passed)")
    else:
        warnings.append("No --ll-ink / --ll-paper tokens found to run WCAG contrast audit")

    # 12. JS Syntax Verification via node --check (if node installed)
    if all_js_parts and shutil.which("node"):
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
            tf.write("\n;\n".join(all_js_parts))
            tmp_js = Path(tf.name)
        try:
            res = subprocess.run(["node", "--check", str(tmp_js)], capture_output=True, text=True)
            if res.returncode == 0:
                passes.append(f"JS syntax valid (node --check across {len(all_js_parts)} script block(s))")
            else:
                errors.append(f"JS syntax error: {res.stderr.strip()[:240]}")
        finally:
            tmp_js.unlink(missing_ok=True)

    return {
        "file": str(html_path),
        "size_kb": round(len(raw.encode("utf-8")) / 1024, 1),
        "passes": passes,
        "warnings": warnings,
        "errors": errors,
        "ok": len(errors) == 0,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Looseleaf & Fangao Taste Design QA Auditor")
    ap.add_argument("html", help="Target HTML file to audit")
    ap.add_argument("--strict", action="store_true", help="Fail if any warning is present")
    ap.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = ap.parse_args()

    p = Path(args.html).expanduser().resolve()
    if not p.exists():
        print(f"File not found: {p}", file=sys.stderr)
        return 2

    report = audit_html(p)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"=== Looseleaf QA Audit: {p.name} ({report['size_kb']} KB) ===")
        for ok in report["passes"]:
            print(f"  [PASS] {ok}")
        for w in report["warnings"]:
            print(f"  [WARN] {w}")
        for e in report["errors"]:
            print(f"  [FAIL] {e}")
        verdict = "PASS" if report["ok"] and (not args.strict or not report["warnings"]) else "FAIL"
        print(f"Result: {verdict} ({len(report['passes'])} pass, {len(report['warnings'])} warn, {len(report['errors'])} fail)")

    if not report["ok"]:
        return 1
    if args.strict and report["warnings"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
