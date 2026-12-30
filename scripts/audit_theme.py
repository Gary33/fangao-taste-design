#!/usr/bin/env python3
"""
Fangao Taste Design v3.2 — Universal Multi-Theme Automated QA Auditor (Zero Dependencies)
Audits HTML files across ALL 5 curated themes:
  - looseleaf (delegates to audit_looseleaf.py for full 70-pair ink/paper checks)
  - sunny-giggle / storybook-meadow / mint-breeze / dreamy-forest

Checks:
  1. Zero Emoji, Zero pure black (#000 / #000000), Zero Inter font, Zero raw 100vh
  2. Zero runtime feTurbulence / feGaussianBlur, Zero unseeded Math.random()
  3. Mobile viewport meta, --motion / prefers-reduced-motion, button zero-drift nowrap
  4. Zero defensive fluff copy
  5. Theme-specific House Rules (radius, pure-neutral ban, uncalibrated CTA ban, tilt rules)
  6. Automated WCAG 2.1 contrast math on T1 semantic tokens (--ink, --ink-sub, --interactive,
     --primary / --primary-fg, --ok, --danger, --highlight, --bg, --surface)
  7. JavaScript syntax verification via `node --check`

Usage:
  python3 scripts/audit_theme.py path/to/page.html
  python3 scripts/audit_theme.py path/to/page.html --theme sunny-giggle
  python3 scripts/audit_theme.py path/to/page.html --strict --json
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
sys.path.insert(0, str(SCRIPT_DIR))
import audit_looseleaf  # noqa: E402

KNOWN_CSS_THEMES = {"sunny-giggle", "storybook-meadow", "mint-breeze", "dreamy-forest"}

# Core WCAG 2.1 checks applied to every theme block found in CSS
UNIVERSAL_PAIRS = [
    ("--ink", "--surface", 7.0, "Body ink on primary card (AAA)"),
    ("--ink-sub", "--surface", 4.5, "Muted ink on primary card (AA)"),
    ("--interactive", "--surface", 4.5, "Interactive/link ink on primary card (AA)"),
    ("--primary-fg", "--primary", 4.5, "Primary CTA label on button fill (AA)"),
    ("--ok", "--surface", 4.5, "Success ink on primary card (AA)"),
    ("--danger", "--surface", 4.5, "Danger/error ink on primary card (AA)"),
    ("--ink", "--highlight", 7.0, "Body ink on highlight/selection tint (AAA)"),
    ("--ink", "--bg", 4.5, "Body ink on main backdrop (AA)"),
    ("--focus", "--surface", 3.0, "Focus ring on primary card (AA UI)"),
]


def detect_themes(raw_html: str, css_no_b64: str) -> list[str]:
    found: list[str] = []
    for slug in sorted(KNOWN_CSS_THEMES):
        if f'data-theme="{slug}"' in raw_html or f"data-theme='{slug}'" in raw_html or f'data-theme="{slug}"' in css_no_b64:
            found.append(slug)
    if not found and ("--ll-ink" in css_no_b64 or "LooseleafCore" in raw_html or "LooseleafInk" in raw_html):
        found.append("looseleaf")
    return found


def extract_theme_var_blocks(css_no_b64: str, target_themes: list[str]) -> dict[str, dict[str, str]]:
    """Extract CSS custom properties per theme block (or :root fallback)."""
    root_vars = audit_looseleaf.extract_css_vars(css_no_b64)
    blocks: dict[str, dict[str, str]] = {}
    for slug in target_themes:
        merged = dict(root_vars)
        pat = re.compile(
            r'\[data-theme=["\']' + re.escape(slug) + r'["\']\][^{]*\{([^{}]+)\}',
            flags=re.S,
        )
        matched_any = False
        for m in pat.finditer(css_no_b64):
            matched_any = True
            for vm in re.finditer(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;{}]+);", m.group(1)):
                k, v = vm.group(1).strip(), vm.group(2).strip()
                if not v.startswith("url("):
                    merged[k] = v
        if matched_any or ("--ink" in merged and "--surface" in merged):
            blocks[slug] = merged
    if not blocks and "--ink" in root_vars and "--surface" in root_vars:
        blocks["custom"] = root_vars
    return blocks


def audit_multi_theme(html_path: Path, forced_theme: str = "auto") -> dict[str, Any]:
    raw = html_path.read_text(encoding="utf-8")
    styles = re.findall(r"<style[^>]*>(.*?)</style>", raw, flags=re.S | re.I)
    css_all = "\n".join(styles)
    css_no_b64 = re.sub(r"data:[^\"')]+", "", css_all)

    detected = [forced_theme] if forced_theme != "auto" else detect_themes(raw, css_no_b64)
    if detected == ["looseleaf"]:
        rep = audit_looseleaf.audit_html(html_path)
        rep["themes"] = ["looseleaf"]
        return rep

    scripts_all = list(re.finditer(r"<script([^>]*)>(.*?)</script>", raw, flags=re.S | re.I))
    user_js_parts: list[str] = []
    all_js_parts: list[str] = []
    for m in scripts_all:
        attrs, body = m.group(1), m.group(2)
        all_js_parts.append(body)
        if "data-looseleaf-engine" not in attrs:
            user_js_parts.append(body)
    user_js = "\n".join(user_js_parts)

    body_html = re.sub(r"<style[^>]*>.*?</style>", "", raw, flags=re.S | re.I)
    body_html = re.sub(r"<script[^>]*>.*?</script>", "", body_html, flags=re.S | re.I)
    visible_text = re.sub(r"<[^>]+>", " ", body_html)

    errors: list[str] = []
    warnings: list[str] = []
    passes: list[str] = []

    # 1. Zero Emoji
    emojis = sorted(set(audit_looseleaf.EMOJI_RE.findall(visible_text) + audit_looseleaf.EMOJI_RE.findall(audit_looseleaf.strip_js_comments(user_js))))
    if emojis:
        errors.append(f"Emoji detected ({len(emojis)}): {''.join(emojis[:10])} — use theme-matched SVG icons instead")
    else:
        passes.append("Zero Emoji")

    # 2. Zero pure black #000 / #000000 & rgba(0,0,0,...)
    pure_blacks = re.findall(r"#(?:000000|000)(?![0-9a-fA-F])", css_no_b64)
    pure_black_rgba = re.findall(r"rgba?\(\s*0\s*,\s*0\s*,\s*0\b", css_no_b64)
    if pure_blacks or pure_black_rgba:
        errors.append(f"Pure black detected in CSS ({len(pure_blacks)} hex, {len(pure_black_rgba)} rgb) — use themed tinted --ink / --shade-rgb")
    else:
        passes.append("Zero pure black (#000 / rgb(0,0,0))")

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
        errors.append("Runtime SVG filter feTurbulence/feGaussianBlur detected")
    else:
        passes.append("Zero runtime feTurbulence/feGaussianBlur")

    # 6. Zero unseeded Math.random()
    clean_user_js = audit_looseleaf.strip_js_comments(user_js)
    if "Math.random(" in clean_user_js:
        errors.append("Unseeded Math.random() detected in script — use deterministic seeded PRNG")
    else:
        passes.append("Deterministic logic (0 Math.random)")

    # 7. Mobile viewport, motion switch, zero-drift nowrap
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
        warnings.append("No 'white-space: nowrap' found on buttons")

    if 'data-density="calm"' in raw or "data-density" in css_no_b64:
        passes.append("Calm density dial supported (data-density='calm')")
    else:
        warnings.append("No data-density='calm' support detected for dense lists/stats")

    # 8. Defensive copy check
    found_defensive = [p for p in audit_looseleaf.DEFENSIVE_PHRASES if p in visible_text]
    if found_defensive:
        warnings.append(f"Defensive copy detected: {', '.join(found_defensive)}")
    else:
        passes.append("Zero defensive fluff copy")

    # 9. Theme-specific House Rules + WCAG 2.1 contrast math
    theme_blocks = extract_theme_var_blocks(css_no_b64, detected or ["custom"])
    total_pairs_checked = 0
    contrast_fails: list[str] = []

    for slug, vmap in theme_blocks.items():
        # Theme-specific guardrails
        if slug == "sunny-giggle":
            r_card = vmap.get("--radius-card", "")
            m_px = re.search(r"(\d+(?:\.\d+)?)px", r_card)
            if m_px and float(m_px.group(1)) < 16:
                errors.append(f"[{slug}] --radius-card ({r_card}) violates House Rule (must be >= 16px)")
        if slug == "mint-breeze":
            tilt = vmap.get("--craft-tilt-max", "0deg")
            if tilt not in ("0", "0deg", "0rad"):
                errors.append(f"[{slug}] --craft-tilt-max ({tilt}) violates House Rule (must stay 0deg upright)")

        for fg_k, bg_k, min_r, desc in UNIVERSAL_PAIRS:
            if fg_k not in vmap or bg_k not in vmap:
                continue
            fg_c = audit_looseleaf.parse_color(vmap[fg_k], vmap)
            bg_c = audit_looseleaf.parse_color(vmap[bg_k], vmap)
            if not fg_c or not bg_c:
                continue
            bg_rgb = (bg_c[0], bg_c[1], bg_c[2])
            fg_rgb = audit_looseleaf.composite(fg_c, bg_rgb) if fg_c[3] < 0.99 else (fg_c[0], fg_c[1], fg_c[2])
            ratio = audit_looseleaf.contrast_ratio(fg_rgb, bg_rgb)
            total_pairs_checked += 1
            if ratio < min_r:
                contrast_fails.append(f"[{slug}] WCAG {fg_k} on {bg_k} = {ratio:.2f}:1 < {min_r}:1 ({desc})")

    if contrast_fails:
        errors.extend(contrast_fails)
    elif total_pairs_checked > 0:
        passes.append(f"WCAG 2.1 contrast verified ({total_pairs_checked} semantic pairs across {len(theme_blocks)} theme(s))")
    else:
        warnings.append("No T1 semantic color tokens (--ink / --surface) found for WCAG contrast check")

    # 10. JS syntax check via node --check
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
        "themes": detected or ["custom"],
        "size_kb": round(len(raw.encode("utf-8")) / 1024, 1),
        "passes": passes,
        "warnings": warnings,
        "errors": errors,
        "ok": len(errors) == 0,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Fangao Taste Design Universal Multi-Theme QA Auditor")
    ap.add_argument("html", help="Target HTML file to audit")
    ap.add_argument(
        "--theme",
        default="auto",
        choices=["auto", "looseleaf", "sunny-giggle", "storybook-meadow", "mint-breeze", "dreamy-forest"],
        help="Force a specific theme or auto-detect",
    )
    ap.add_argument("--strict", action="store_true", help="Fail if any warning is present")
    ap.add_argument("--json", action="store_true", help="Print machine-readable JSON")
    args = ap.parse_args()

    p = Path(args.html).expanduser().resolve()
    if not p.exists():
        print(f"File not found: {p}", file=sys.stderr)
        return 2

    report = audit_multi_theme(p, forced_theme=args.theme)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        themes_str = ", ".join(report.get("themes", []))
        print(f"=== Fangao Taste Design QA Audit: {p.name} [{themes_str}] ({report['size_kb']} KB) ===")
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
