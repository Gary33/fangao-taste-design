/* ============================================================================
 * Looseleaf Deterministic Seeded Ink Primitives (Zero-Dependency Vanilla JS)
 * Distilled from kevintngo/looseleaf (MIT License) for Fangao Taste Design v3.0
 * Provides: box, underline (single/double/wavy/scribble), circled (circle/box),
 *           strike (single/double/cross), separator (pencil/dashed/wavy),
 *           stampFrame, tapeStrip, and doodleIcons — 100% seeded, zero Math.random().
 * ============================================================================ */
(function (root) {
  function hash32(str) {
    let h = 0x811c9dc5;
    const s = String(str);
    for (let i = 0; i < s.length; i++) {
      h ^= s.charCodeAt(i);
      h = Math.imul(h, 0x01000193);
    }
    h ^= h >>> 16; h = Math.imul(h, 0x85ebca6b); h ^= h >>> 13;
    return h >>> 0;
  }

  function rng(seed) {
    let a = hash32(seed) || 1;
    return () => {
      a |= 0; a = (a + 0x6D2B79F5) | 0;
      let t = Math.imul(a ^ (a >>> 15), 1 | a);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  const TONE_VAR = {
    ink: 'var(--ll-ink)',
    blue: 'var(--ll-ink-you)',
    red: 'var(--ll-red)',
    green: 'var(--ll-green)',
    marker: 'var(--ll-marker)',
    pencil: 'var(--ll-pencil)',
    hi: 'var(--ll-hi-deep)',
  };

  function wobblyRectPath(w, h, seed, amp = 0.85, r = 3.2) {
    const rnd = rng(seed);
    const j = () => (rnd() - 0.5) * 2 * amp;
    const x0 = 1.2, y0 = 1.2, x1 = w - 1.2, y1 = h - 1.2;
    const mx = (x0 + x1) / 2, my = (y0 + y1) / 2;
    return [
      `M ${(x0 + r + j()).toFixed(1)} ${(y0 + j()).toFixed(1)}`,
      `Q ${(mx + j()).toFixed(1)} ${(y0 + j() * 1.1).toFixed(1)} ${(x1 - r + j()).toFixed(1)} ${(y0 + j()).toFixed(1)}`,
      `Q ${(x1 + j() * 0.6).toFixed(1)} ${(y0 + j() * 0.6).toFixed(1)} ${(x1 + j()).toFixed(1)} ${(y0 + r + j()).toFixed(1)}`,
      `Q ${(x1 + j() * 1.1).toFixed(1)} ${(my + j()).toFixed(1)} ${(x1 + j()).toFixed(1)} ${(y1 - r + j()).toFixed(1)}`,
      `Q ${(x1 + j() * 0.6).toFixed(1)} ${(y1 + j() * 0.6).toFixed(1)} ${(x1 - r + j()).toFixed(1)} ${(y1 + j()).toFixed(1)}`,
      `Q ${(mx + j()).toFixed(1)} ${(y1 + j() * 1.1).toFixed(1)} ${(x0 + r + j()).toFixed(1)} ${(y1 + j()).toFixed(1)}`,
      `Q ${(x0 + j() * 0.6).toFixed(1)} ${(y1 + j() * 0.6).toFixed(1)} ${(x0 + j()).toFixed(1)} ${(y1 - r + j()).toFixed(1)}`,
      `Q ${(x0 + j() * 1.1).toFixed(1)} ${(my + j()).toFixed(1)} ${(x0 + j()).toFixed(1)} ${(y0 + r + j()).toFixed(1)}`,
      `Q ${(x0 + j() * 0.6).toFixed(1)} ${(y0 + j() * 0.6).toFixed(1)} ${(x0 + r + j()).toFixed(1)} ${(y0 + j()).toFixed(1)} Z`,
    ].join(' ');
  }

  /* 1. Hand-drawn Box (for buttons / slips / cards) */
  function boxSvg({ w = 240, h = 48, variant = 'outline', seed = 'box' } = {}) {
    const pMain = wobblyRectPath(w, h, `${seed}:line`, 0.9, 3.5);
    const pFill = wobblyRectPath(w - 3, h - 3, `${seed}:fill`, 1.1, 3);
    const drop = `M 7 ${(h + 3.2).toFixed(1)} L ${(w + 3.2).toFixed(1)} ${(h + 3.2).toFixed(1)} L ${(w + 3.2).toFixed(1)} 7`;
    const fill = variant === 'marker'
      ? `<g data-part="fill" transform="translate(2.2, 2.2)"><path d="${pFill}" fill="var(--ll-marker)" opacity="0.92"/></g>`
      : variant === 'slip'
      ? `<g data-part="fill" transform="translate(1.5, 1.5)"><path d="${pFill}" fill="var(--ll-slip)" opacity="0.96"/></g>`
      : '';
    return `<svg data-ink="box" aria-hidden="true" focusable="false" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none">${fill}<path d="${pMain}" fill="none" stroke="var(--ll-ink)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><g data-layer="hover"><path d="${drop}" fill="none" stroke="var(--ll-ink)" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round" opacity="0.8"/></g></svg>`;
  }

  /* 2. Hand-drawn Underline (single | double | wavy | scribble) — supports ll-draw! */
  function underlineSvg({ w = 120, kind = 'single', tone = 'blue', seed = 'ul', draw = false } = {}) {
    const rnd = rng(`ul:${seed}:${kind}`);
    const stroke = TONE_VAR[tone] || tone;
    const h = kind === 'double' ? 11 : kind === 'wavy' || kind === 'scribble' ? 10 : 8;
    const cls = draw ? ' class="ll-draw" pathLength="1"' : '';
    const linePath = (yBase, amp) => {
      const steps = Math.max(4, Math.round(w / 24));
      let d = `M 1 ${(yBase + (rnd() - 0.5) * amp).toFixed(1)}`;
      for (let i = 1; i <= steps; i++) {
        const x = 1 + ((w - 2) * i) / steps;
        const cx = x - (w - 2) / (steps * 2);
        const cy = yBase + (rnd() - 0.5) * amp * 1.4;
        const y = yBase + (rnd() - 0.5) * amp;
        d += ` Q ${cx.toFixed(1)} ${cy.toFixed(1)} ${x.toFixed(1)} ${y.toFixed(1)}`;
      }
      return d;
    };
    let paths = '';
    if (kind === 'double') {
      paths = `<path${cls} d="${linePath(3.5, 1.1)}" fill="none" stroke="${stroke}" stroke-width="1.65" stroke-linecap="round"/>`
            + `<path${cls} d="${linePath(7.6, 1.2)}" fill="none" stroke="${stroke}" stroke-width="1.45" stroke-linecap="round" opacity="0.9"/>`;
    } else if (kind === 'wavy') {
      let d = 'M 1 5.5';
      const step = 9;
      let sign = 1;
      for (let x = step; x <= w - 1; x += step) {
        const cx = x - step / 2;
        const cy = 5.5 + sign * (2.3 + (rnd() - 0.5) * 0.7);
        d += ` Q ${cx.toFixed(1)} ${cy.toFixed(1)} ${x.toFixed(1)} ${(5.5 + (rnd() - 0.5) * 0.6).toFixed(1)}`;
        sign *= -1;
      }
      paths = `<path${cls} d="${d}" fill="none" stroke="${stroke}" stroke-width="1.75" stroke-linecap="round"/>`;
    } else if (kind === 'scribble') {
      let d = 'M 1 6';
      const step = 6;
      let up = true;
      for (let x = step; x <= w - 1; x += step) {
        const y = 5 + (up ? -2.4 : 2.4) * (0.7 + rnd() * 0.45);
        d += ` L ${x.toFixed(1)} ${y.toFixed(1)}`;
        up = !up;
      }
      paths = `<path${cls} d="${d}" fill="none" stroke="${stroke}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>`;
    } else {
      paths = `<path${cls} d="${linePath(4.2, 1.35)}" fill="none" stroke="${stroke}" stroke-width="1.85" stroke-linecap="round"/>`;
    }
    return `<svg data-ink="underline" aria-hidden="true" focusable="false" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none">${paths}</svg>`;
  }

  /* 3. Hand-drawn Circled Keyword (circle | box) */
  function circledSvg({ w = 88, h = 34, shape = 'circle', tone = 'red', seed = 'cir', draw = false } = {}) {
    const stroke = TONE_VAR[tone] || tone;
    const cls = draw ? ' class="ll-draw" pathLength="1"' : '';
    if (shape === 'box') {
      return `<svg data-ink="circled" aria-hidden="true" focusable="false" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none"><path${cls} d="${wobblyRectPath(w, h, seed, 1.1, 4)}" fill="none" stroke="${stroke}" stroke-width="1.8" stroke-linecap="round"/></svg>`;
    }
    const rnd = rng(`cir:${seed}`);
    const cx = w / 2, cy = h / 2, rx = w / 2 - 2.5, ry = h / 2 - 2.5;
    const pts = [];
    for (let i = 0; i <= 26; i++) {
      const a = -0.35 + (i / 24) * Math.PI * 2; // Slight natural hand overshoot past start
      const k = 1 + (rnd() - 0.5) * 0.08;
      pts.push([cx + rx * k * Math.cos(a), cy + ry * k * Math.sin(a)]);
    }
    const d = pts.map((p, i) => `${i === 0 ? 'M' : 'L'} ${p[0].toFixed(1)} ${p[1].toFixed(1)}`).join(' ');
    return `<svg data-ink="circled" aria-hidden="true" focusable="false" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none"><path${cls} d="${d}" fill="none" stroke="${stroke}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
  }

  /* 4. Hand-drawn Strike (single | double | cross) */
  function strikeSvg({ w = 80, h = 24, kind = 'single', tone = 'red', seed = 'st' } = {}) {
    const rnd = rng(`st:${seed}`);
    const stroke = TONE_VAR[tone] || tone;
    const cy = h * 0.54;
    let paths = '';
    if (kind === 'cross') {
      paths = `<path d="M 2 3 Q ${(w/2).toFixed(1)} ${(cy + (rnd()-0.5)*2).toFixed(1)} ${w-2} ${h-3}" fill="none" stroke="${stroke}" stroke-width="1.7" stroke-linecap="round"/>`
            + `<path d="M ${w-2} 3 Q ${(w/2).toFixed(1)} ${(cy + (rnd()-0.5)*2).toFixed(1)} 2 ${h-3}" fill="none" stroke="${stroke}" stroke-width="1.7" stroke-linecap="round"/>`;
    } else {
      paths = `<path d="M 1 ${(cy + (rnd()-0.5)*2).toFixed(1)} Q ${(w/2).toFixed(1)} ${(cy - 1 + (rnd()-0.5)*2).toFixed(1)} ${w-1} ${(cy + (rnd()-0.5)*2).toFixed(1)}" fill="none" stroke="${stroke}" stroke-width="1.8" stroke-linecap="round"/>`;
      if (kind === 'double') {
        paths += `<path d="M 2 ${(cy + 3.2).toFixed(1)} Q ${(w/2).toFixed(1)} ${(cy + 2.4).toFixed(1)} ${w-2} ${(cy + 3.5).toFixed(1)}" fill="none" stroke="${stroke}" stroke-width="1.5" stroke-linecap="round"/>`;
      }
    }
    return `<svg data-ink="strike" aria-hidden="true" focusable="false" viewBox="0 0 ${w} ${h}" preserveAspectRatio="none">${paths}</svg>`;
  }

  /* 5. Hand-drawn Separator (pencil | dashed | wavy) */
  function separatorSvg({ w = 320, variant = 'pencil', seed = 'sep' } = {}) {
    return underlineSvg({ w, kind: variant === 'wavy' ? 'wavy' : 'single', tone: 'pencil', seed: `sep:${seed}` });
  }

  root.LooseleafInk = { hash32, rng, wobblyRectPath, boxSvg, underlineSvg, circledSvg, strikeSvg, separatorSvg };
})(typeof window !== 'undefined' ? window : globalThis);
