/* Runs inside the page for design_engine.py. Reads computed styles and boxes, so it sees what the
   reader sees, whatever produced it: Tailwind, CSS-in-JS, a component library, or plain CSS. */
(() => {
  const CTX = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
  const round = (n, d = 0) => Math.round(n * 10 ** d) / 10 ** d;

  // Any CSS colour, oklch included, becomes [r, g, b, a] by painting one pixel.
  const cache = new Map();
  function rgba(css) {
    if (cache.has(css)) return cache.get(css);
    CTX.canvas.width = CTX.canvas.height = 1;
    CTX.clearRect(0, 0, 1, 1);
    CTX.fillStyle = 'rgba(0,0,0,0)';
    CTX.fillStyle = css;
    CTX.fillRect(0, 0, 1, 1);
    const [r, g, b, a] = CTX.getImageData(0, 0, 1, 1).data;
    const out = [r, g, b, a / 255];
    cache.set(css, out);
    return out;
  }
  const over = (top, base) => [0, 1, 2].map((i) => top[i] * top[3] + base[i] * (1 - top[3])).concat(1);
  function lum(c) {
    const [r, g, b] = c.map((v) => { v /= 255; return v <= 0.04045 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; });
    return 0.2126 * r + 0.7152 * g + 0.0722 * b;
  }
  function contrast(a, b) {
    const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m);
    return (x + 0.05) / (y + 0.05);
  }
  function hsl([r, g, b]) {
    r /= 255; g /= 255; b /= 255;
    const max = Math.max(r, g, b), min = Math.min(r, g, b), d = max - min, l = (max + min) / 2;
    if (!d) return [0, 0, l];
    const h = max === r ? ((g - b) / d + 6) % 6 : max === g ? (b - r) / d + 2 : (r - g) / d + 4;
    return [h * 60, d / (1 - Math.abs(2 * l - 1)), l];
  }
  // Chroma, not HSL saturation: a near-white cream has high saturation and almost no colour.
  const chroma = (c) => (Math.max(c[0], c[1], c[2]) - Math.min(c[0], c[1], c[2])) / 255;

  function visible(el) {
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return false;
    return el.checkVisibility ? el.checkVisibility({ opacityProperty: true, visibilityProperty: true }) : getComputedStyle(el).visibility !== 'hidden';
  }
  const ownText = (el) => [...el.childNodes].filter((n) => n.nodeType === 3).map((n) => n.data).join(' ').replace(/\s+/g, ' ').trim();
  const text = (el) => (el.innerText || el.textContent || '').replace(/\s+/g, ' ').trim();
  function name(el) {
    if (el.id) return '#' + CSS.escape(el.id);
    const cls = [...el.classList].filter((c) => /^[\w-]+$/.test(c)).slice(0, 2).map((c) => '.' + c).join('');
    const parent = el.parentElement;
    const tag = el.localName + cls;
    if (cls || !parent || parent === document.body) return tag;
    return (parent.id ? '#' + parent.id : parent.localName + [...parent.classList].filter((c) => /^[\w-]+$/.test(c)).slice(0, 1).map((c) => '.' + c).join('')) + ' > ' + tag;
  }
  // null when an image or gradient sits behind the text: its contrast cannot be read from styles.
  function backdrop(el) {
    const stack = [];
    for (let n = el; n; n = n.parentElement) {
      const cs = getComputedStyle(n);
      if (cs.backgroundImage !== 'none') return null;
      const c = rgba(cs.backgroundColor);
      if (c[3] > 0) stack.push(c);
      if (c[3] === 1) break;
      if (cs.position === 'absolute' || cs.position === 'fixed') if (!stack.length) return null;
    }
    return stack.reverse().reduce((base, c) => over(c, base), [255, 255, 255, 1]);
  }
  function surface(el) {
    const cs = getComputedStyle(el);
    const parent = el.parentElement ? backdrop(el.parentElement) : null;
    const bg = rgba(cs.backgroundColor);
    const filled = bg[3] > 0.02 && (!parent || contrast(over(bg, parent), parent) > 1.015);
    const edges = ['Top', 'Right', 'Bottom', 'Left'].filter((s) => parseFloat(cs['border' + s + 'Width']) > 0 &&
      cs['border' + s + 'Style'] !== 'none' && rgba(cs['border' + s + 'Color'])[3] > 0.03);
    const shadow = cs.boxShadow !== 'none' && !/^rgba\(0, 0, 0, 0\)/.test(cs.boxShadow);
    return { boxed: filled || edges.length === 4 || shadow, filled, edges, shadow, radius: parseFloat(cs.borderTopLeftRadius) || 0, cs };
  }

  function look() {
    const W = innerWidth, H = innerHeight, findings = [];
    const add = (rule, level, el, message, fix) => findings.push({ rule, level, at: el ? name(el) : 'page', text: el ? text(el).slice(0, 60) : '', message, fix });
    const all = [...document.body.querySelectorAll('*')].filter((el) => !el.closest('svg, script, style, noscript, template') || el.localName === 'svg');
    const vis = all.filter(visible);
    const texts = vis.filter((el) => ownText(el).length > 1 && el.localName !== 'svg');

    /* ---- text ---- */
    const sizes = new Map(), families = new Map();
    let chars = 0;
    for (const el of texts) {
      const cs = getComputedStyle(el), n = ownText(el).length, px = round(parseFloat(cs.fontSize), 1);
      sizes.set(px, (sizes.get(px) || 0) + n);
      const fam = cs.fontFamily.split(',')[0].replace(/["']/g, '').trim();
      families.set(fam, (families.get(fam) || 0) + n);
      chars += n;
    }
    const top = (map) => [...map].sort((a, b) => b[1] - a[1]);
    const bodySize = top(sizes)[0]?.[0] || 16;
    const headings = vis.filter((el) => /^h[1-4]$/.test(el.localName) && text(el));
    const h1 = headings.find((el) => el.localName === 'h1');
    const maxSize = Math.max(...sizes.keys(), bodySize);
    if (sizes.size > 7) add('type-sprawl', 'warn', null, `${sizes.size} text sizes rendered (${[...sizes.keys()].sort((a, b) => a - b).join(', ')} px)`, 'keep the five or six that mark a real difference in rank');
    if (headings.length > 2 && maxSize / bodySize < 1.25) add('flat-type', 'warn', headings[0], `largest text is only ${round(maxSize / bodySize, 2)} times the body size`, 'make the page name or the lead figure clearly larger');

    // A family that never loaded: the browser silently shows a fallback and the chosen voice is gone.
    const generic = new Set(['serif', 'sans-serif', 'monospace', 'system-ui', 'ui-monospace', 'ui-sans-serif', 'ui-serif', 'ui-rounded', 'cursive', 'fantasy', '-apple-system', 'blinkmacsystemfont', 'inherit', '']);
    const measure = (font) => { CTX.font = font; return CTX.measureText('mmmMMMwwwlli10OQ@Rgaj').width; };
    for (const [fam] of top(families)) {
      if (generic.has(fam.toLowerCase())) continue;
      const missing = ['monospace', 'serif', 'sans-serif'].every((g) => measure(`40px "${fam}", ${g}`) === measure(`40px ${g}`));
      if (missing) add('font-not-loaded', 'error', null, `"${fam}" is named first but is not available, so a fallback is shown`, 'load the font file, or name the system font you really want');
    }

    const lowContrast = [], tiny = [], long = [], tight = [];
    for (const el of texts) {
      const cs = getComputedStyle(el), px = parseFloat(cs.fontSize), r = el.getBoundingClientRect();
      const words = ownText(el);
      if (/[\p{L}\p{N}]/u.test(words) && !el.closest('[disabled], [aria-disabled="true"], [aria-hidden="true"]')) {
        const bg = backdrop(el);
        if (bg) {
          const ink = over(rgba(cs.color), bg);
          const big = px >= 24 || (px >= 18.66 && parseInt(cs.fontWeight, 10) >= 700);
          const ratio = contrast(ink, bg);
          if (ratio < (big ? 3 : 4.5)) lowContrast.push([el, ratio]);
        }
        if (px < 12) tiny.push(el);
      }
      if (words.length > 90 && (el.localName === 'p' || el.localName === 'li' || el.localName === 'div')) {
        const lh = parseFloat(cs.lineHeight) || px * 1.2, lines = r.height / lh;
        CTX.font = `${cs.fontWeight} ${px}px ${cs.fontFamily}`;
        const perLine = (r.width - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight)) / (CTX.measureText(words).width / words.length);
        if (lines > 1.8 && perLine > 85) long.push([el, perLine]);
        if (lines > 1.8 && lh / px < 1.3) tight.push([el, lh / px]);
      }
    }
    const worst = (list) => list.sort((a, b) => a[1] - b[1])[0];
    if (lowContrast.length) add('low-contrast', 'error', worst(lowContrast)[0], `${lowContrast.length} texts below the WCAG AA ratio, lowest ${round(worst(lowContrast)[1], 2)}:1`, 'darken or lighten the text role until body text reaches 4.5:1');
    if (tiny.length > 2) add('tiny-text', 'warn', tiny[0], `${tiny.length} texts smaller than 12 px`, 'raise the smallest role to 12 px or more');
    if (long.length) add('long-lines', 'warn', long[0][0], `about ${Math.round(Math.max(...long.map((l) => l[1])))} characters per line`, 'limit reading text to 60 to 75 characters');
    if (tight.length) add('tight-leading', 'warn', tight[0][0], `line height ${round(tight[0][1], 2)} on running text`, 'use 1.4 to 1.6 for paragraphs');

    // Text that has layout but stays invisible after load: usually a reveal script that never ran.
    const ghost = all.filter((el) => ownText(el).length > 12 && !el.closest('[hidden], [aria-hidden="true"], dialog:not([open])')).filter((el) => {
      const r = el.getBoundingClientRect();
      if (r.width < 40 || r.height < 8) return false;
      let o = 1;
      for (let n = el; n; n = n.parentElement) { const cs = getComputedStyle(n); if (cs.visibility === 'hidden' || cs.pointerEvents === 'none') return false; o *= parseFloat(cs.opacity); }
      return o < 0.05;
    });
    if (ghost.length) add('invisible-at-rest', 'error', ghost[0], `${ghost.length} texts take up space but are fully transparent after load and scroll`, 'make visible the default and let motion start from there');

    /* ---- surfaces ---- */
    const boxes = [];
    for (const el of vis) {
      if (/^(a|button|input|select|textarea|img|svg|video|canvas|td|th|tr|table|thead|tbody|body|main|header|footer|nav|span|label|code|kbd|hr|dialog)$/.test(el.localName)) continue;
      const r = el.getBoundingClientRect();
      if (r.width < 120 || r.height < 56 || r.width > W * 0.97) continue;
      const s = surface(el);
      if (s.boxed && s.radius > 0 && text(el)) boxes.push({ el, r, s });
    }
    const boxed = new Set(boxes.map((b) => b.el));
    const inBox = (el) => { for (let n = el.parentElement; n; n = n.parentElement) if (boxed.has(n)) return n; return null; };
    const nested = boxes.filter((b) => { const p = inBox(b.el); return p && p.getBoundingClientRect().width < W * 0.9; });
    if (nested.length > 1) add('card-in-card', nested.length > 3 ? 'error' : 'warn', nested[0].el, `${nested.length} rounded boxes sit inside another rounded box`, 'remove the inner boxes; group with space or one hairline');

    const stripe = boxes.filter(({ s }) => {
      if (s.radius < 3) return false;
      const w = ['Top', 'Right', 'Bottom', 'Left'].map((e) => parseFloat(s.cs['border' + e + 'Width']) || 0);
      const m = Math.max(...w), i = w.indexOf(m);
      return m >= 2 && w.filter((x) => x === m).length === 1 && chroma(rgba(s.cs['border' + ['Top', 'Right', 'Bottom', 'Left'][i] + 'Color'])) > 0.12;
    });
    if (stripe.length) add('edge-stripe', 'warn', stripe[0].el, `${stripe.length} rounded boxes carry a coloured bar on one side`, 'use the heading, an icon that means something, or a full border');

    const glow = vis.filter((el) => {
      const s = getComputedStyle(el).boxShadow;
      if (s === 'none') return false;
      return s.split(/,(?![^(]*\))/).some((part) => {
        const colour = part.match(/(?:rgba?|oklch|oklab|color|hsla?)\([^)]*\)/)?.[0];
        const nums = part.replace(colour || '', '').match(/-?[\d.]+px/g)?.map(parseFloat) || [];
        return colour && nums[2] >= 14 && rgba(colour)[3] > 0.08 && chroma(rgba(colour)) > 0.2 && !/inset/.test(part);
      });
    });
    if (glow.length) add('coloured-glow', 'warn', glow[0], `${glow.length} elements cast a coloured shadow`, 'use a neutral shadow, only on things that float');

    /* ---- repeated structure ---- */
    const shape = (el, depth = 3) => el.localName + (depth ? '(' + [...el.children].filter(visible).map((c) => shape(c, depth - 1)).join(',') + ')' : '');
    const grids = [];
    for (const el of vis) {
      const kids = [...el.children].filter(visible);
      if (kids.length < 3 || kids.length > 12 || el.closest('table, nav, footer, ul[role="listbox"], form, header')) continue;
      const rs = kids.map((k) => k.getBoundingClientRect());
      const row = rs.filter((r) => Math.abs(r.top - rs[0].top) < 4);
      if (row.length < 3 || Math.max(...row.map((r) => r.width)) - Math.min(...row.map((r) => r.width)) > 6 || rs[0].width < 130 || rs[0].height < 60) continue;
      if (new Set(kids.map((k) => shape(k))).size !== 1) continue;
      const first = kids[0];
      const icon = first.querySelector('svg, i[class*="icon"], img');
      const small = icon && icon.getBoundingClientRect().width <= 72;
      const title = first.querySelector('h2, h3, h4, strong, b, [class*="title"]');
      const big = [...first.querySelectorAll('*')].concat(first).find((k) => parseFloat(getComputedStyle(k).fontSize) >= 22 && /^[^\p{L}]*\d[\d.,%+\s]*\p{L}{0,4}\+?$/u.test(ownText(k)));
      grids.push({ el, kids, kind: big ? 'stat' : small && title ? 'icon-card' : 'other', boxed: boxed.has(first) });
    }
    const iconGrids = grids.filter((g) => g.kind === 'icon-card'), statGrids = grids.filter((g) => g.kind === 'stat');
    if (iconGrids.length) add('icon-card-grid', iconGrids.length > 1 ? 'error' : 'warn', iconGrids[0].el, `${iconGrids.reduce((n, g) => n + g.kids.length, 0)} identical blocks of small icon, title, and text`, 'rank the points: show the strongest with evidence, turn the rest into a list, or cut them');
    if (statGrids.length) add('stat-strip', 'warn', statGrids[0].el, `${statGrids[0].kids.length} equal boxes with one big number each`, 'lead with the number someone acts on; put the others in a sentence or a table');

    const kickers = headings.filter((h) => {
      const p = h.previousElementSibling;
      if (!p || !visible(p) || /^(h\d|img|svg|nav|table|ul|ol|form|button|a)$/.test(p.localName)) return false;
      const t = text(p), ps = parseFloat(getComputedStyle(p).fontSize), hs = parseFloat(getComputedStyle(h).fontSize);
      return t.length > 1 && t.length < 48 && ps <= 16 && hs / ps >= 1.5 && h.getBoundingClientRect().top - p.getBoundingClientRect().bottom < 40 && p.getBoundingClientRect().height < 48;
    });
    if (kickers.length > 1) add('repeated-kicker', kickers.length > 2 ? 'error' : 'warn', kickers[0].previousElementSibling, `${kickers.length} headings have a small label above them`, 'delete the labels; keep one only where it says something the heading cannot');

    /* ---- first screen ---- */
    let centredHero = false;
    if (h1 && h1.getBoundingClientRect().top < H) {
      const hr = h1.getBoundingClientRect(), mid = Math.abs((hr.left + hr.right) / 2 - W / 2) < 24;
      centredHero = mid && getComputedStyle(h1).textAlign === 'center';
      const nearby = vis.filter((el) => /^(a|button)$/.test(el.localName) && text(el)).filter((el) => {
        const r = el.getBoundingClientRect();
        return r.top >= hr.bottom - 4 && r.top < hr.bottom + 260 && r.height >= 32;
      });
      const prev = h1.previousElementSibling;
      const chip = !!prev && visible(prev) && text(prev).length < 60 && [prev, ...prev.children].some((n) => { const s = surface(n); return s.boxed && s.radius >= 10; });
      if (centredHero && nearby.length >= 2 && W > 700) add('template-hero', chip ? 'error' : 'warn', h1, `centred headline${chip ? ' under a badge' : ''}, text, and ${nearby.length} buttons in a stack`, 'open with the product itself: its screen, object, place, or one real result');
      if (W > 700 && hr.height > H * 0.5) add('headline-fills-screen', 'warn', h1, 'the headline covers more than half of the first screen', 'shorten the sentence before shrinking the type');
    }

    /* ---- colour ---- */
    const area = new Map(), hues = [];
    for (const el of vis) {
      const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
      if (cs.backgroundImage.includes('gradient(')) {
        const stops = [...cs.backgroundImage.matchAll(/(?:rgba?|oklch|oklab|hsla?|color)\([^)]*\)/g)].map((m) => rgba(m[0])).filter((c) => c[3] > 0.15 && chroma(c) > 0.2).map((c) => hsl(c)[0]);
        const spread = stops.length > 1 ? Math.max(...stops) - Math.min(...stops) : 0;
        const clipped = (cs.webkitBackgroundClip || cs.backgroundClip) === 'text';
        if (clipped && stops.length) add('gradient-text', 'error', el, 'text filled with a gradient', 'use solid ink; size and weight carry the rank');
        else if (Math.min(spread, 360 - spread) > 25 && r.width * r.height > 2500) add('two-hue-gradient', 'error', el, `background runs between hues ${Math.round(Math.min(...stops))} and ${Math.round(Math.max(...stops))}`, 'use one flat colour from the palette, or a real image');
        for (const h of stops) hues.push([h, Math.min(r.width * r.height, W * H) * 0.5]);
      }
      const c = rgba(cs.backgroundColor);
      if (c[3] > 0.5) {
        const a = Math.min(r.width, W) * Math.min(r.height, H * 2);
        area.set(cs.backgroundColor, (area.get(cs.backgroundColor) || 0) + a);
        if (chroma(c) > 0.18) hues.push([hsl(c)[0], a]);
      }
      if (ownText(el) && chroma(rgba(cs.color)) > 0.25) hues.push([hsl(rgba(cs.color))[0], ownText(el).length * parseFloat(cs.fontSize) ** 2 * 0.25]);
    }
    const buckets = new Map();
    for (const [h, a] of hues) buckets.set(Math.round(h / 30) % 12 * 30, (buckets.get(Math.round(h / 30) % 12 * 30) || 0) + a);
    const accent = top(buckets)[0]?.[0] ?? null;
    const page = backdrop(document.body) || rgba(getComputedStyle(document.body).backgroundColor);
    const [ph, , pl] = hsl(page);
    const pc = chroma(page);
    const ground = pl < 0.25 ? 'dark' : pc > 0.015 && pc < 0.14 && pl > 0.85 ? (ph >= 20 && ph <= 70 ? 'cream' : 'tinted-light') : pl > 0.9 ? 'white' : pc >= 0.14 ? 'colour' : 'mid';
    if (ground === 'dark' && accent !== null && accent >= 180 && accent <= 300 && (glow.length || findings.some((f) => /gradient/.test(f.rule)))) add('dark-neon', 'error', null, 'dark page with a blue to violet accent and glow or gradient', 'decide light or dark from where the reader sits, and take the accent from the product');

    /* ---- controls and honesty ---- */
    const links = vis.filter((el) => el.localName === 'a');
    const dead = links.filter((a) => ['', '#'].includes((a.getAttribute('href') || '').trim()));
    if (dead.length) add('dead-link', dead.length > 2 ? 'error' : 'warn', dead[0], `${dead.length} links go nowhere`, 'link to a real page or remove them');
    if (W < 500) {
      const small = vis.filter((el) => /^(button|input|select)$/.test(el.localName) || el.getAttribute('role') === 'button' || (el.localName === 'a' && getComputedStyle(el).display !== 'inline'))
        .filter((el) => { const r = el.getBoundingClientRect(); return Math.min(r.width, r.height) < 24; });
      if (small.length) add('small-target', 'error', small[0], `${small.length} controls are smaller than 24 px on a phone`, 'give each a hit area of 44 px where there is room');
    }
    const broken = [...document.images].filter((i) => visible(i) && i.complete && !i.naturalWidth);
    if (broken.length) add('broken-image', 'error', broken[0], `${broken.length} images do not load`, 'supply the file or remove the slot');
    const standin = [...document.images].filter((i) => /placehold|picsum|dummyimage|placekitten|unsplash\.com\/random|source\.unsplash|via\.placeholder/i.test(i.currentSrc || i.src));
    if (standin.length) add('stand-in-image', 'error', standin[0], `${standin.length} images come from a placeholder service`, 'use a real photo or drawing of the product, or a layout that needs no image');
    const stock = vis.filter((el) => el.localName === 'svg' && /lucide|heroicon|tabler|feather|ph-|bi-|fa-/.test(el.getAttribute('class') || ''));
    const looping = vis.filter((el) => { const cs = getComputedStyle(el); return cs.animationName !== 'none' && cs.animationIterationCount.includes('infinite') && !el.closest('[role="progressbar"], [aria-busy="true"]'); });
    if (looping.length) add('endless-motion', 'warn', looping[0], `${looping.length} elements animate forever`, 'loop only while something is really loading or live');

    /* ---- fingerprint ---- */
    const blocks = texts.filter((el) => ownText(el).length > 20);
    const centred = blocks.filter((el) => getComputedStyle(el).textAlign === 'center').length / (blocks.length || 1);
    const radii = boxes.map((b) => b.s.radius).concat(vis.filter((e) => e.localName === 'button').map((e) => surface(e).radius)).sort((a, b) => a - b);
    const radius = radii.length ? radii[Math.floor(radii.length / 2)] : 0;
    const side = vis.find((el) => /^(aside|nav)$/.test(el.localName) && el.getBoundingClientRect().height > H * 0.6 && el.getBoundingClientRect().width < W * 0.35);
    const displayEl = h1 || headings[0];
    const displayFamily = displayEl ? getComputedStyle(displayEl).fontFamily : top(families)[0]?.[0] || '';
    const isSerif = /serif/i.test(displayFamily.replace(/sans-serif/gi, '')) || /georgia|times|garamond|playfair|fraunces|newsreader|lora|merriweather|instrument serif|spectral|bodoni|caslon/i.test(displayFamily);
    const media = vis.filter((el) => /^(img|video|canvas|picture)$/.test(el.localName) && el.getBoundingClientRect().width > 160).length;
    const table = vis.some((el) => el.localName === 'table');
    const bodyTop = [...document.querySelectorAll('main > *, body > section, main section')].filter(visible).filter((el, i, a) => !a.some((o) => o !== el && o.contains(el)));
    const kind = (el) => {
      const g = grids.find((x) => el.contains(x.el));
      if (el.contains(h1)) return centredHero ? 'hero-centred' : 'opening';
      if (g) return g.kind === 'stat' ? 'stats' : g.kind === 'icon-card' ? 'icon-cards' : 'grid';
      if (el.querySelector('table')) return 'table';
      if (el.querySelector('form, input')) return 'form';
      if (el.querySelector('img, video, canvas')) return 'media';
      return el.getBoundingClientRect().height < 320 && el.querySelector('a, button') ? 'call' : 'text';
    };
    return {
      findings, problems: problems().map(parse),
      fingerprint: {
        ground, accent, display: isSerif ? 'serif' : /mono/i.test(displayFamily) ? 'mono' : 'sans',
        family: displayFamily.split(',')[0].replace(/["']/g, '').trim(),
        radius: radius < 2 ? 'square' : radius <= 8 ? 'small' : radius <= 20 ? 'round' : 'bubble',
        alignment: centred > 0.5 ? 'centred' : centred > 0.2 ? 'mixed' : 'start',
        navigation: side ? 'side' : vis.some((e) => e.localName === 'nav' || e.localName === 'header') ? 'top' : 'none',
        opening: centredHero ? 'hero-centred' : side ? 'app-shell' : table ? 'table' : media ? 'image' : 'text',
        surfaces: boxes.length > 6 ? 'many-boxes' : boxes.length > 2 ? 'some-boxes' : 'open',
        scale: maxSize / bodySize > 3.2 ? 'large' : maxSize / bodySize > 1.8 ? 'medium' : 'quiet',
        sequence: bodyTop.slice(0, 10).map(kind),
      },
      facts: {
        sizes: [...sizes.keys()].sort((a, b) => a - b), families: top(families).map((f) => f[0]), bodySize, maxSize,
        stockIcons: stock.length, ownImages: media, boxes: boxes.length, characters: chars, title: document.title,
      },
    };
  }

  /* ---------------------------------------------------------------- worst-case data */
  const LONG = {
    name: ['Raden Ajeng Kusumaningtyas Prawirodirdjo', 'Muhammad Al-Fatih Nur Rahmansyah Harahap', 'Ni Luh Gede Ayu Wulandari Suryaningsih', 'Li'],
    mail: 'raden.ajeng.kusumaningtyas+tagihan@koperasi-sumber-makmur-sejahtera.example.co.id',
    phrase: ['Penggantian pipa saluran air bersih gedung serbaguna lantai dua', 'Surat keterangan pindah domisili antarprovinsi untuk satu keluarga', 'Ya'],
    word: 'Pertanggungjawaban',
  };
  const parse = (p) => { const [at, rule, message] = p.split('|'); return { at, rule, message }; };
  // Text kept for screen readers lives in a box of a pixel or two.
  const hiddenForSight = (el) => {
    for (let n = el; n && n !== document.body; n = n.parentElement) {
      const cs = getComputedStyle(n);
      if (/hidden|clip/.test(cs.overflowX) && (n.clientWidth <= 2 || n.clientHeight <= 2)) return true;
    }
    return false;
  };
  // How far the words themselves pass the box: a speech bubble's tail or a badge is not text.
  const textPast = (el) => {
    const range = document.createRange(), box = el.getBoundingClientRect();
    range.selectNodeContents(el);
    const t = range.getBoundingClientRect();
    return { right: t.right - box.right, bottom: t.bottom - box.bottom };
  };
  const problems = () => {
    const out = new Set(), W = document.documentElement.clientWidth;
    if (document.documentElement.scrollWidth > W + 1) out.add('page|sideways-scroll|the page scrolls sideways by ' + (document.documentElement.scrollWidth - W) + ' px');
    for (const el of document.body.querySelectorAll('*')) {
      if (el.closest('svg, script, style') || !visible(el) || hiddenForSight(el)) continue;
      const cs = getComputedStyle(el), r = el.getBoundingClientRect(), at = name(el);
      if (ownText(el) && !/^(input|select|option|textarea)$/.test(el.localName)) {
        const wide = el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0, tall = el.scrollHeight > el.clientHeight + 4 && el.clientHeight > 0;
        const clipX = /hidden|clip/.test(cs.overflowX), clipY = /hidden|clip/.test(cs.overflowY);
        const trimmed = cs.textOverflow === 'ellipsis' || (cs.webkitLineClamp && cs.webkitLineClamp !== 'none');
        if (r.width > 2 && r.height > 2) {
          if ((wide && clipX || tall && clipY) && !trimmed) out.add(at + '|cut-off|text is cut with no ellipsis');
          else if (wide && cs.overflowX === 'visible' && cs.display !== 'inline' && textPast(el).right > 2) out.add(at + '|spills|text runs outside its box');
          else if (tall && cs.overflowY === 'visible' && surface(el).boxed && textPast(el).bottom > 2) out.add(at + '|spills|text runs out of the bottom of its box');
        }
      }
      if (/^(button|a)$/.test(el.localName) && (r.left < -1 || r.right > W + 1)) {
        let scroller = false;
        for (let n = el.parentElement; n && n !== document.body; n = n.parentElement) if (/auto|scroll/.test(getComputedStyle(n).overflowX)) scroller = true;
        if (!scroller) out.add(at + '|out-of-reach|a control is pushed off the screen');
      }
      if (el.localName === 'img' && el.naturalWidth && cs.objectFit === 'fill' && Math.abs(r.width / r.height - el.naturalWidth / el.naturalHeight) > 0.15 * (el.naturalWidth / el.naturalHeight)) out.add(at + '|squashed|image is stretched out of proportion');
      const own = [...el.childNodes].find((n) => n.nodeType === 3 && n.data.trim());
      if (own && r.width > 2) {
        // An ordinary word that lands on two lines was cut in the middle. Addresses and codes may be.
        for (const m of own.data.matchAll(/(?<!\S)\p{L}{4,16}(?=[\s,.;:!?]|$)/gu)) {
          const range = document.createRange();
          range.setStart(own, m.index); range.setEnd(own, m.index + m[0].length);
          const lines = new Set([...range.getClientRects()].map((q) => Math.round(q.top)));
          if (lines.size > 1) { out.add(at + '|broken-word|the word "' + m[0] + '" is split across lines'); break; }
        }
      }
    }
    for (const el of document.body.querySelectorAll('*')) {
      const cs = getComputedStyle(el), r = el.getBoundingClientRect();
      if (/^(50|100)%$/.test(cs.borderRadius) && r.height >= 16 && r.height < 120 && r.width < r.height * 0.9 && cs.visibility !== 'hidden') out.add(name(el) + '|squashed|a round element is no longer round');
    }
    return [...out];
  };

  function stress() {
    const before = new Set(problems().map((p) => p.split('|').slice(0, 2).join('|')));
    // Things with a size of their own: they must keep it whatever the text does.
    const fixed = [...document.body.querySelectorAll('*')].filter((el) => visible(el) && !el.closest('svg *')).filter((el) => {
      const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
      return r.width > 8 && (/^(img|svg|button)$/.test(el.localName) || (!text(el) && r.width < 120 && r.height < 120 && surface(el).boxed) || (r.width < 160 && cs.whiteSpace === 'nowrap' && surface(el).boxed));
    }).map((el) => [el, el.getBoundingClientRect().width]);
    let changed = 0;
    const put = (el, value) => { const n = [...el.childNodes].find((c) => c.nodeType === 3 && c.data.trim()); if (n) { n.data = value; changed++; } };
    const signature = (el) => el.localName + '.' + [...el.classList].sort().join('.');
    const lists = [...document.body.querySelectorAll('*')].filter((el) => !el.closest('nav, svg, select, form') && el.children.length > 1);
    const done = new Set();
    for (const list of lists) {
      const rows = [...list.children].filter(visible);
      if (rows.length < 2 || new Set(rows.map(signature)).size > Math.max(1, rows.length / 2) || /^(p|h\d|button|a|span|tr|thead)$/.test(list.localName)) continue;
      // A value that several rows share is a status or category: it grows a little, it does not become a sentence.
      const counts = new Map();
      for (const row of rows) for (const t of new Set([...row.querySelectorAll('*')].map(ownText).filter(Boolean))) counts.set(t, (counts.get(t) || 0) + 1);
      const states = new Set([...counts].filter(([, n]) => n > 1).map(([t]) => t));
      rows.slice(0, 40).forEach((row, i) => {
        if (done.has(row) || [...done].some((d) => d.contains(row))) return;
        done.add(row);
        let first = true;
        for (const el of [row, ...row.querySelectorAll('*')]) {
          const t = ownText(el);
          if (!t || el.closest('button, svg, th') || !visible(el)) continue;
          if (/@/.test(t)) put(el, LONG.mail);
          else if (/^[^\p{L}\d]*(?:Rp|IDR|\$|€)/u.test(t)) put(el, t.replace(/[\d.,]+/, i % 2 ? '0' : '1.284.500.750'));
          else if (/^[^\p{L}\d]{0,2}[\d.,]+\s*\D{0,8}$/u.test(t)) put(el, t.replace(/[\d.,]+/, i % 2 ? '0' : '1.284.500'));
          else if (/^[A-Z]{1,5}[-/ ]?\d+/.test(t)) put(el, t + '-0087');
          else if (/\d/.test(t) && t.length < 16) continue;
          else if (states.has(t)) put(el, t.length < 24 ? t + ' sejak kemarin' : t);
          else if (first) put(el, /\s/.test(t) ? LONG.name[i % 4] : LONG.word);
          else if (t.length < 60) put(el, LONG.phrase[i % 3]);
          if (!/^\D{0,3}[\d.,]+/.test(t)) first = false;
        }
      });
    }
    // Labels grow by about a third in translation.
    for (const el of document.querySelectorAll('button, a[class], label')) {
      const t = ownText(el);
      if (visible(el) && t.length > 2 && t.length < 32 && ![...done].some((d) => d.contains(el))) put(el, t + ' ' + 'sekarang juga'.slice(0, Math.max(4, Math.ceil(t.length / 3))));
    }
    document.body.offsetHeight;
    const shrunk = fixed.filter(([el, w]) => el.isConnected && el.getBoundingClientRect().width < w * 0.85)
      .map(([el, w]) => `${name(el)}|squashed|shrinks from ${round(w)} to ${round(el.getBoundingClientRect().width)} px`);
    return { changed, problems: [...problems(), ...new Set(shrunk)].filter((p) => !before.has(p.split('|').slice(0, 2).join('|'))).map(parse) };
  }

  window.__maxilunDesign = { look, stress };
})();
