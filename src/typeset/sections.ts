import type { BookMeta, HeadingRole, Section, SectionKind, TemplateSettings } from '../model/types.ts';
import { renderMarkdown, renderInline, markdownHtml, htmlFragment } from '../md/render.ts';
import { splitFrontMatter, fmString } from '../md/frontmatter.ts';
import { ORNAMENT_SETS, sceneBreakHtml, type OrnamentSet } from './ornaments.ts';
import { formatLabel, escapeHtml, yieldToMain } from '../util.ts';
import { roundedWords } from '../model/words.ts';
import { FONTS } from './fonts.ts';
import { bibliographyHtml, LABEL, type CiteCtx } from '../md/cite.ts';
import type { IndexEntry } from '../md/terms.ts';
import { plainTitle, sectionTitle } from '../model/defaults.ts';
export { sectionTitle };

export interface TocEntry {
  id: string;
  kind: 'part' | 'chapter' | 'section' | 'back' | 'sub' | 'subsub'; // sub/subsub: headings inside a chapter
  hnum?: string; // local section number ("1.2"), prefixed with the chapter's at assembly
  inChapter?: boolean;
  title: string; // inline HTML
  plain: string;
}

export interface RenderCtx {
  settings: TemplateSettings;
  meta: BookMeta;
  assetUrl: (id: string) => string | undefined;
  bookWords: number;
  toc: TocEntry[]; // only used when rendering the contents page
  cite: CiteCtx | null;
  index: IndexEntry[]; // only used when rendering the index
}

export interface Rendered {
  id: string;
  kind: SectionKind;
  hidden: boolean;
  /** Content for a single fixed page (title page, dedication…). Falls back to flow if it overflows. */
  fixed: HTMLElement | null;
  /** Elements placed directly on the page (frames, corners) rather than in the text block. */
  decor: HTMLElement[];
  opener: HTMLElement | null;
  blocks: HTMLElement[];
  notes: Map<string, HTMLElement>;
  toc: TocEntry[];
  rh: string; // running-head title for pages of this section
  pageClass: string;
}

const h = (tag: string, cls = '', html = ''): HTMLElement => {
  const el = document.createElement(tag);
  if (cls) el.className = cls;
  if (html) el.innerHTML = html;
  return el;
};

const textOf = (html: string) => { const d = document.createElement('div'); d.innerHTML = html; return (d.textContent || '').trim(); };

function fillTokens(text: string, meta: BookMeta, s: TemplateSettings): string {
  return text
    .replace(/\{author\}/g, meta.author || 'the author')
    .replace(/\{title\}/g, plainTitle(meta))
    .replace(/\{year\}/g, meta.year)
    .replace(/\{thisYear\}/g, String(new Date().getFullYear()))
    .replace(/\{publisher\}/g, meta.publisher)
    .replace(/\{font\}/g, FONTS[s.type.body]?.name || 'a serif');
}

function headingRole(el: Element, s: TemplateSettings): HeadingRole | null {
  const m = /^H([1-6])$/.exec(el.tagName);
  if (!m) return null;
  return s.headings[`h${m[1]}` as keyof TemplateSettings['headings']] || 'minor';
}

function opener(kind: 'chapter' | 'section' | 'about' | 'toc', titleHtml: string, sub: string, set: OrnamentSet, s: TemplateSettings, tocId: string): HTMLElement {
  const el = h('header', `opener opener-${kind}${kind === 'about' || kind === 'toc' ? ' opener-small' : ''}`);
  el.dataset.rh = textOf(titleHtml);
  if (tocId) el.dataset.tocId = tocId;
  if (set.headpiece && kind === 'chapter') el.appendChild(h('div', 'op-head', set.headpiece));
  const label = h('div', 'op-label');
  if (kind === 'chapter') { label.dataset.label = 'chapter'; label.textContent = formatLabel(s.chapter.label, 1); }
  el.appendChild(label);
  el.appendChild(h('h1', 'op-title', titleHtml));
  if (sub) el.appendChild(h('div', 'op-sub', sub));
  if (s.chapter.ornament && set.chapter && kind !== 'toc') el.appendChild(h('div', 'op-orn', set.chapter));
  return el;
}

/** Wraps the first N words of a paragraph in a small-caps lead-in span (never past its first line break). */
function leadIn(p: HTMLElement, words: number): void {
  const walker = document.createTreeWalker(p, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
  let count = 0;
  let started = false;
  const nodes: Text[] = [];
  let seenText = false;
  while (walker.nextNode()) {
    const n = walker.currentNode;
    if (n.nodeType === Node.ELEMENT_NODE) { if ((n as Element).tagName === 'BR' && seenText) break; continue; }
    if ((n as Text).data.trim()) seenText = true;
    nodes.push(n as Text);
  }
  for (const t of nodes) {
    if (count >= words) break;
    if (t.parentElement?.closest('.fn-ref, code')) continue;
    const s = t.data;
    let i = 0;
    let end = s.length;
    let stop = false;
    while (i < s.length) {
      while (i < s.length && /\s/.test(s[i])) i++;
      if (i >= s.length) break;
      started = true;
      let j = i;
      while (j < s.length && !/\s/.test(s[j])) j++;
      count++;
      const word = s.slice(i, j);
      if (count >= words || /[.,;:!?—–)]$/.test(word)) { end = j; stop = true; break; }
      i = j;
    }
    if (!started) continue;
    const take = stop ? end : s.length;
    if (take <= 0) continue;
    if (take < s.length) t.splitText(take);
    const span = document.createElement('span');
    span.className = 'lead-in';
    t.replaceWith(span);
    span.appendChild(t);
    if (stop) break;
  }
}

function isPlainParagraph(el: Element): boolean {
  if (el.tagName !== 'P' || el.classList.contains('ind')) return false;
  const text = (el.textContent || '').trim();
  return text.length > 0 && !el.querySelector('img');
}

// Arguments: a line opening with a label — P1:, P2.1:, A3:, R1., C: — is a premise, assumption, rule or
// conclusion. A colon, a full stop or a tab ends the label.
// (Read from HTML, where a no-break space after the colon is written &nbsp;.)
const ARG_LABEL = /^(?:\s|&nbsp;)*([A-Z]{1,2}\d{0,3}(?:\.\d{1,3})*'*)(?:\s|&nbsp;)*(?:[:.](?:\s|&nbsp;)+|\t(?:\s|&nbsp;)*)/;
/** One argument line: its label in a column, the text hanging beside it; `level` steps it in (sub-premises). */
const argLine = (m: RegExpExecArray, line: string, level = 0) =>
  h('p', `arg-line ${m[1].startsWith('C') ? 'arg-concl' : 'arg-prem'}${level ? ` arg-l${Math.min(level, 4)}` : ''}`, `<span class="arg-label">${m[1]} </span>${line.slice(m[0].length)}`);
const argLines = (el: Element | undefined, orIndented = false): string[] | null => {
  if (!el || !(isPlainParagraph(el) || (orIndented && el.tagName === 'P' && el.classList.contains('ind')))) return null;
  const lines = el.innerHTML.split(/<br\s*\/?>\s*/);
  return lines.every((l) => ARG_LABEL.test(l)) ? lines : null;
};

/**
 * A paragraph whose every line is labelled (or a labelled line among others) becomes an argument:
 * one block per premise or conclusion, its label in a column and the text hanging beside it.
 */
function argument(el: HTMLElement, prev?: Element, next?: Element): HTMLElement[] | null {
  const lines = argLines(el);
  if (!lines || (lines.length < 2 && !argLines(prev, true) && !argLines(next, true))) return null;
  const first = Number(el.dataset.line || 0);
  const out = lines.map((line, k) => {
    const p = argLine(ARG_LABEL.exec(line)!, line);
    if (el.dataset.line) p.dataset.line = String(first + k);
    return p;
  });
  // A final conclusion never starts a page alone.
  if (out[out.length - 1].classList.contains('arg-concl')) out[out.length - 2]?.classList.add('keep-next');
  return out;
}

/** Rough width (em) of a label in lining, tabular figures: wide enough for capitals, figures and points. */
const labelWidth = (label: string) => [...label].reduce((w, c) => w + (/[A-Z]/.test(c) ? 0.74 : /\d/.test(c) ? 0.56 : 0.3), 0) + 0.75;

/**
 * Sizes each argument's label columns to its labels, level by level, so a long
 * label (P3.2.1.1) never runs into its text: a step's label starts where its
 * parent's text does, and its text hangs one column of its own level further in.
 */
function fitArgColumns(blocks: HTMLElement[]): void {
  for (let i = 0; i < blocks.length; i++) {
    if (!blocks[i].classList.contains('arg-line')) continue;
    let j = i;
    while (j < blocks.length && blocks[j].classList.contains('arg-line')) j++;
    const run = blocks.slice(i, j);
    const level = (p: HTMLElement) => Number(/\barg-l(\d)/.exec(p.className)?.[1] || 0);
    const cols: number[] = [];
    for (const p of run) {
      const l = level(p);
      cols[l] = Math.max(cols[l] || 2.6, labelWidth(p.querySelector('.arg-label')?.textContent?.trim() || ''));
    }
    for (let l = 0; l < cols.length; l++) cols[l] ??= 2.6;
    for (const p of run) {
      const l = level(p);
      const start = cols.slice(0, l).reduce((a, b) => a + b, 0);
      p.style.setProperty('--arg-col', `${cols[l].toFixed(2)}em`);
      p.style.setProperty('--arg-in', `${start.toFixed(2)}em`);
    }
    i = j - 1;
  }
}

/** Sets runs of three or more capitals (NATO, UNESCO, 1990s USA) in small caps, as book typography does; roman numerals are left alone. */
function abbrSmallCaps(root: Element): void {
  const re = /\b[A-Z][A-Z0-9&]{1,}[A-Z0-9]\b/g;
  const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  const nodes: Text[] = [];
  while (walker.nextNode()) nodes.push(walker.currentNode as Text);
  for (const t of nodes) {
    if (!/[A-Z]{3}/.test(t.data) || t.parentElement?.closest('code, pre, .math, .lead-in, .abbr, .h-num, a')) continue;
    const parts = t.data.split(re);
    const caps = t.data.match(re) || [];
    if (!caps.some((c) => !/^[IVXLCDM]+$/.test(c))) continue;
    const frag = document.createDocumentFragment();
    parts.forEach((txt, i) => {
      if (txt) frag.append(txt);
      const c = caps[i];
      if (!c) return;
      if (/^[IVXLCDM]+$/.test(c)) { frag.append(c); return; }
      const span = document.createElement('span');
      span.className = 'abbr';
      span.textContent = c;
      frag.append(span);
    });
    t.replaceWith(frag);
  }
}

/** Post-processes rendered Markdown: heading roles, scene breaks, drop caps, figures, notes. */
function processFlow(frag: DocumentFragment, ctx: RenderCtx, sec: Section, set: OrnamentSet, numbered: boolean) {
  const s = ctx.settings;
  const notes = new Map<string, HTMLElement>();
  const fnSection = frag.querySelector('section.footnotes');
  if (fnSection) {
    for (const fn of Array.from(fnSection.querySelectorAll<HTMLElement>('.fn'))) {
      const id = fn.dataset.fn!;
      const num = h('span', 'fn-num', String(Number(id) + 1));
      const firstP = fn.querySelector('p');
      (firstP || fn).prepend(num);
      notes.set(id, fn);
    }
    fnSection.remove();
  }
  for (const img of Array.from(frag.querySelectorAll('img'))) {
    const src = img.getAttribute('src') || '';
    if (src.startsWith('asset:')) {
      const url = ctx.assetUrl(src.slice(6));
      if (url) img.setAttribute('src', url);
      else img.replaceWith(h('span', 'missing-img', `[missing image: ${escapeHtml(img.getAttribute('alt') || src)}]`));
    }
  }

  const blocks: HTMLElement[] = [];
  const toc: TocEntry[] = [];
  let leadTitle: string | null = null;
  let leadSub = '';
  let wantDrop = numbered || sec.kind === 'section';
  let afterBreak = false;
  let n = 0;
  const num = [0, 0];
  const children = Array.from(frag.children) as HTMLElement[];
  for (let i = 0; i < children.length; i++) {
    const el = children[i];
    const role = headingRole(el, s);
    if (role === 'chapter' || role === 'part') {
      const titleHtml = el.innerHTML;
      if (role === 'chapter' && blocks.length === 0 && leadTitle === null && (sec.kind === 'chapter' || sec.kind === 'section' || sec.kind === 'about')) {
        leadTitle = titleHtml; // the section's own title
        const next = children[i + 1];
        if (next && /^H[1-6]$/.test(next.tagName) && headingRole(next, s) === 'subsection') { leadSub = next.innerHTML; i++; }
        continue;
      }
      const id = `${sec.id}:h${++n}`;
      if (role === 'chapter') {
        const op = opener(sec.kind === 'section' ? 'section' : 'chapter', titleHtml, '', set, s, id);
        op.classList.add('force-break');
        blocks.push(op);
        toc.push({ id, kind: sec.kind === 'section' ? 'section' : 'chapter', title: titleHtml, plain: textOf(titleHtml) });
      } else {
        const part = h('div', 'inflow-part fixed-content part-page force-break full-page');
        part.dataset.tocId = id;
        part.dataset.rh = textOf(titleHtml);
        const lbl = h('div', 'pt-label'); lbl.dataset.label = 'part'; lbl.textContent = formatLabel(s.chapter.partLabel, 1);
        part.append(lbl, h('h1', 'pt-title', titleHtml));
        if (set.rule) part.appendChild(h('div', 'pt-orn', set.chapter || set.rule));
        blocks.push(part);
        toc.push({ id, kind: 'part', title: titleHtml, plain: textOf(titleHtml) });
      }
      wantDrop = true;
      afterBreak = false;
      num[0] = num[1] = 0;
      continue;
    }
    if (role) {
      el.classList.add(`h-${role}`, 'sw-atomic'); // a heading is never split across pages
      if (s.numberHeadings && (role === 'section' || role === 'subsection')) {
        if (role === 'section') { num[0]++; num[1] = 0; } else num[1]++;
        const hn = role === 'section' ? String(num[0]) : `${num[0]}.${num[1]}`;
        const span = h('span', 'h-num', hn + '\u2002');
        span.dataset.hnum = hn;
        el.prepend(span);
      }
      // In a book of arguments, a section's own number (## 2.5 …) is marked, for the running head (§ 2.5).
      const own = s.type.arguments && !s.numberHeadings && (role === 'section' || role === 'subsection') ? /^(\d+(?:\.\d+)*)\.?\s+/.exec(el.innerHTML) : null;
      if (own) el.innerHTML = `<span class="h-lead">${own[1]}\u2002</span>${el.innerHTML.slice(own[0].length)}`;
      if (role === 'section' || role === 'subsection') {
        const id = `${sec.id}:h${++n}`;
        el.dataset.tocId = id;
        const title = el.cloneNode(true) as HTMLElement;
        title.querySelector('.h-num')?.remove();
        title.querySelectorAll('.idx, .fn-ref').forEach((x) => x.remove());
        toc.push({ id, kind: role === 'section' ? 'sub' : 'subsub', title: title.innerHTML, plain: textOf(title.innerHTML), hnum: el.querySelector<HTMLElement>('.h-num')?.dataset.hnum, inChapter: sec.kind === 'chapter' });
      }
      if (role === 'runin') el.classList.add('h-minor');
      blocks.push(el);
      afterBreak = true;
      continue;
    }
    if (el.tagName === 'HR') {
      const sb = h('div', 'scene-break', sceneBreakHtml(s.sceneBreak, set));
      if (el.dataset.line) sb.dataset.line = el.dataset.line;
      blocks.push(sb);
      afterBreak = true;
      continue;
    }
    const figLabel = el.tagName === 'P' && el.children.length === 1 && el.firstElementChild!.tagName === 'IMG' ? /^\s*(?:\{#(fig:[\w:.-]+)\})?\s*$/.exec(el.textContent || '') : null;
    if (figLabel) {
      // ![Caption](image){#fig:label} → "Figure 3. Caption" (an image title, if given, wins)
      const img = el.firstElementChild as HTMLImageElement;
      const fig = h('figure', 'img-fig');
      fig.dataset.line = el.dataset.line || '';
      fig.appendChild(img);
      const n = figLabel[1] && ctx.cite?.refs.get(figLabel[1]);
      const cap = escapeHtml(img.getAttribute('title') || (figLabel[1] ? img.alt : ''));
      if (cap || n) fig.appendChild(h('figcaption', '', `${n ? `<span class="cap-label">Figure ${n}.</span> ` : ''}${cap}`));
      blocks.push(fig);
      continue;
    }
    if (el.tagName === 'P' && (children[i + 1]?.tagName === 'TABLE' || blocks.at(-1)?.tagName === 'TABLE') && /^Table:\s/.test(el.textContent || '')) {
      // "Table: Caption {#tbl:label}" just before or after a table → a numbered caption above it
      const m = LABEL.exec(el.textContent || '');
      const n = m && m[2] === 'tbl' && ctx.cite?.refs.get(m[1]);
      el.innerHTML = `${n ? `<span class="cap-label">Table ${n}.</span> ` : ''}${el.innerHTML.replace(/^\s*Table:\s*/, '').replace(/\s*\{#tbl:[\w:.-]+\}\s*$/, '')}`;
      el.className = 'tbl-cap keep-next';
      if (blocks.at(-1)?.tagName === 'TABLE') blocks.splice(blocks.length - 1, 0, el); else blocks.push(el);
      continue;
    }
    // A labelled line indented with Tab is a nested step (P2.1 under P2): one label column in per Tab.
    const sub = s.type.arguments && el.tagName === 'P' && el.classList.contains('ind') ? ARG_LABEL.exec(el.innerHTML) : null;
    if (sub) {
      const p = argLine(sub, el.innerHTML, Number(/\bind(\d)/.exec(el.className)?.[1] || 1));
      if (el.dataset.line) p.dataset.line = el.dataset.line;
      blocks.push(p);
      wantDrop = afterBreak = false;
      continue;
    }
    const arg = s.type.arguments ? argument(el, children[i - 1], children[i + 1]) : null;
    if (arg) {
      blocks.push(...arg);
      wantDrop = afterBreak = false;
      continue;
    }
    if (isPlainParagraph(el)) {
      if (wantDrop) {
        // Small-cap first words only ever accompany a drop cap, and a drop cap only running prose:
        // not text set line by line (a deliberate line break), nor an opening of a line or less.
        const prose = !el.querySelector('br') && (el.textContent || '').trim().length > 80;
        if (s.dropCap.enabled && prose && /^[\s“"‘'(\[]*[\p{L}\p{N}]/u.test(el.textContent || '')) {
          el.classList.add('dropcap');
          if (s.leadIn.mode === 'words') leadIn(el, s.leadIn.words);
          else if (s.leadIn.mode === 'line') el.classList.add('leadin-line');
        } else el.classList.add('first');
        wantDrop = false;
      } else if (afterBreak) {
        el.classList.add('after-break');
      }
      afterBreak = false;
    } else if (el.tagName !== 'DIV' || !el.classList.contains('force-break')) {
      // blockquotes etc. before the first paragraph keep the drop cap for later
      afterBreak = false;
    }
    blocks.push(el);
  }

  if (s.footnotes === 'endnotes' && notes.size) {
    const en = h('div', 'endnotes');
    en.appendChild(h('div', 'en-title', 'Notes'));
    for (const fn of notes.values()) en.appendChild(fn);
    blocks.push(en);
    notes.clear();
  } else {
    // page-bottom notes reference the number shown in the text
  }
  fitArgColumns(blocks);
  if (s.type.abbrSmallCaps) for (const b of [...blocks, ...notes.values()]) abbrSmallCaps(b);
  return { blocks, notes, toc, leadTitle, leadSub };
}

// ───────── Fixed pages ─────────

function titlePage(ctx: RenderCtx, set: OrnamentSet): { content: HTMLElement; decor: HTMLElement[] } {
  const { meta, settings: s } = ctx;
  const tp = s.titlePage;
  if (tp.layout === 'manuscript') {
    const c = h('div', 'fixed-content ms-title-page');
    const author = meta.author || 'Author Name';
    const contact = [meta.extra.legal_name || author, meta.extra.address || meta.extra.contact || '', meta.extra.email || '', meta.extra.phone || '', meta.extra.website || '']
      .filter(Boolean).join('\n');
    c.append(
      h('div', 'ms-contact', escapeHtml(contact)),
      h('div', 'ms-words', `about ${roundedWords(ctx.bookWords)} words`),
      h('div', 'ms-center', `<div class="ms-title">${escapeHtml(plainTitle(meta))}</div>${meta.subtitle ? `<div>${escapeHtml(meta.subtitle)}</div>` : ''}<div>by ${escapeHtml(meta.extra.pen_name || author)}</div>`),
    );
    return { content: c, decor: [] };
  }
  const c = h('div', 'fixed-content title-page');
  const title = escapeHtml(meta.title.trim() || 'Untitled Book');
  c.appendChild(h('div', 'tp-title', title));
  if (set.rule) c.appendChild(h('div', 'tp-rule', set.rule));
  if (meta.subtitle) c.appendChild(h('div', 'tp-subtitle', renderInline(meta.subtitle, meta.language)));
  if (meta.author) {
    c.appendChild(h('div', 'tp-by', 'by'));
    c.appendChild(h('div', 'tp-author', escapeHtml(meta.author)));
  }
  c.appendChild(h('div', 'tp-spacer'));
  if (set.fleuron) c.appendChild(h('div', 'tp-fleuron', set.fleuron));
  if (meta.publisher) c.appendChild(h('div', 'tp-publisher', escapeHtml(meta.publisher)));
  if (meta.year) c.appendChild(h('div', 'tp-year', escapeHtml(meta.year)));
  c.appendChild(h('div', 'tp-foot-gap'));
  const decor: HTMLElement[] = [];
  if (tp.frame !== 'none') decor.push(h('div', `tp-frame tp-frame-${tp.frame}`));
  if (tp.corners && set.corner) for (const pos of ['tl', 'tr', 'bl', 'br']) decor.push(h('div', `tp-corner ${pos}`, set.corner));
  return { content: c, decor };
}

function epigraph(frag: DocumentFragment): void {
  for (const p of Array.from(frag.querySelectorAll('p'))) {
    const t = (p.textContent || '').trim();
    if (/^(—|–|--|―)/.test(t)) {
      p.classList.add('attrib');
      // normalise the leading dash
      const walker = document.createTreeWalker(p, NodeFilter.SHOW_TEXT);
      const first = walker.nextNode() as Text | null;
      if (first) first.data = first.data.replace(/^\s*(—|–|--|―)\s*/, '— ');
    }
  }
}

// ───────── Entry point ─────────

export function renderSection(sec: Section, ctx: RenderCtx): Rendered {
  const s = ctx.settings;
  const set = ORNAMENT_SETS[s.ornaments] || ORNAMENT_SETS.classic;
  const lang = ctx.meta.language || 'en';
  const base: Rendered = {
    id: sec.id, kind: sec.kind, hidden: s.hiddenKinds.includes(sec.kind), fixed: null, decor: [], opener: null,
    blocks: [], notes: new Map(), toc: [], rh: '', pageClass: `k-${sec.kind}`,
  };
  const fm = splitFrontMatter(sec.content);
  const lineOffset = fm.lines;

  switch (sec.kind) {
    case 'title': {
      const { content, decor } = titlePage(ctx, set);
      return { ...base, fixed: content, decor };
    }
    case 'copyright': {
      const c = h('div', 'fixed-content copyright-page');
      c.appendChild(renderMarkdown(fillTokens(fm.body, ctx.meta, s), { lang, lineOffset, cite: ctx.cite, breaks: s.type.lineBreaks !== false }));
      return { ...base, fixed: c };
    }
    case 'dedication': {
      const c = h('div', 'fixed-content dedication-page');
      const body = h('div', 'ded-body');
      body.appendChild(renderMarkdown(fm.body, { lang, lineOffset, cite: ctx.cite, breaks: s.type.lineBreaks !== false }));
      c.appendChild(body);
      return { ...base, fixed: c };
    }
    case 'epigraph': {
      const c = h('div', 'fixed-content epigraph-page');
      const frag = renderMarkdown(fm.body, { lang, lineOffset, cite: ctx.cite, breaks: s.type.lineBreaks !== false });
      epigraph(frag);
      c.appendChild(frag);
      return { ...base, fixed: c };
    }
    case 'part': {
      const c = h('div', 'fixed-content part-page');
      const frag = renderMarkdown(fm.body, { lang, lineOffset, cite: ctx.cite, breaks: s.type.lineBreaks !== false });
      let titleHtml = escapeHtml(fmString(fm.data.title) || sec.title);
      const firstHeading = frag.firstElementChild;
      if (firstHeading && /^H[1-6]$/.test(firstHeading.tagName)) { titleHtml = firstHeading.innerHTML; firstHeading.remove(); }
      const lbl = h('div', 'pt-label'); lbl.dataset.label = 'part'; lbl.textContent = formatLabel(s.chapter.partLabel, 1);
      c.append(lbl, h('h1', 'pt-title', titleHtml));
      if (set.chapter || set.rule) c.appendChild(h('div', 'pt-orn', set.chapter || set.rule));
      if (frag.childNodes.length) { const b = h('div', 'pt-body'); b.appendChild(frag); c.appendChild(b); }
      return { ...base, fixed: c, toc: [{ id: sec.id, kind: 'part', title: titleHtml, plain: textOf(titleHtml) }], rh: textOf(titleHtml) };
    }
    case 'toc': {
      const title = escapeHtml(fmString(fm.data.title) || sec.title || 'Contents');
      const op = opener('toc', title, '', set, s, '');
      const blocks: HTMLElement[] = [];
      for (const e of ctx.toc) {
        if ((e.kind === 'sub' && s.tocDepth < 2) || (e.kind === 'subsub' && s.tocDepth < 3)) continue;
        const row = h('div', `toc-entry toc-${e.kind}${(e.kind === 'sub' || e.kind === 'subsub') && !e.hnum ? ' toc-nonum' : ''}`);
        const label = h('span', 'toc-label');
        if (e.kind === 'chapter') label.dataset.tocLabel = e.id;
        if (e.hnum) { label.dataset.tocHnum = e.hnum; if (e.inChapter) label.dataset.chap = '1'; label.textContent = e.hnum; }
        row.append(label, h('span', 'toc-title', e.title), h('span', 'toc-leader'));
        const num = h('span', 'toc-num', '0');
        num.dataset.tocRef = e.id;
        row.appendChild(num);
        blocks.push(row);
      }
      return { ...base, opener: op, blocks, rh: textOf(title) };
    }
    case 'index': {
      const title = renderInline(fmString(fm.data.title) || sec.title || 'Index', lang);
      const row = (cls: string, text: string, ref: string) => { const r = h('div', `idx-entry ${cls}`, `<span class="idx-term">${escapeHtml(text)}</span><span class="idx-pages" data-idx-ref="${escapeHtml(ref)}"></span>`); return r; };
      const blocks: HTMLElement[] = [];
      let letter = '';
      for (const e of ctx.index) {
        const l = e.term.normalize('NFD')[0].toUpperCase();
        if (l !== letter) { letter = l; blocks.push(h('div', 'idx-letter keep-next', escapeHtml(/\p{L}/u.test(l) ? l : '#'))); }
        blocks.push(row('', e.term, e.term));
        for (const s of e.subs) blocks.push(row('idx-sub', s, `${e.term}!${s}`));
      }
      if (!blocks.length) blocks.push(h('p', 'idx-empty', 'Mark terms in your text with {^Term} — or select a word and press ⌘⇧X — and they appear here with their page numbers.'));
      return { ...base, opener: opener('toc', title, '', set, s, sec.id), blocks, toc: [{ id: sec.id, kind: 'back', title, plain: textOf(title) }], rh: textOf(title) };
    }
    case 'bibliography': {
      const title = renderInline(fmString(fm.data.title) || sec.title || 'Bibliography', lang);
      const blocks = (ctx.cite ? bibliographyHtml(ctx.cite) : []).map((html) => h('p', 'bib-entry', html));
      return { ...base, opener: opener('section', title, '', set, s, sec.id), blocks, toc: [{ id: sec.id, kind: 'back', title, plain: textOf(title) }], rh: textOf(title) };
    }
    default:
      return flowSection(sec, ctx, renderMarkdown(fm.body, { lang, lineOffset, cite: ctx.cite, breaks: s.type.lineBreaks !== false }), base);
  }
}

const FLOW_KINDS = new Set<SectionKind>(['title', 'copyright', 'dedication', 'epigraph', 'part', 'toc', 'index', 'bibliography']);

/**
 * renderSection, in steps for running text: Markdown, then HTML, then the page blocks, giving
 * way to typing between them, so a long chapter never holds up a keystroke for the whole render.
 */
export async function renderSectionAsync(sec: Section, ctx: RenderCtx): Promise<Rendered> {
  if (FLOW_KINDS.has(sec.kind)) return renderSection(sec, ctx);
  const s = ctx.settings;
  const fm = splitFrontMatter(sec.content);
  const html = markdownHtml(fm.body, { lang: ctx.meta.language || 'en', lineOffset: fm.lines, cite: ctx.cite, breaks: s.type.lineBreaks !== false });
  await yieldToMain();
  const frag = htmlFragment(html, fm.body);
  await yieldToMain();
  return flowSection(sec, ctx, frag, {
    id: sec.id, kind: sec.kind, hidden: s.hiddenKinds.includes(sec.kind), fixed: null, decor: [], opener: null,
    blocks: [], notes: new Map(), toc: [], rh: '', pageClass: `k-${sec.kind}`,
  });
}

/** Running text (chapters, sections, front and back matter written as prose): blocks, opener, contents entries. */
function flowSection(sec: Section, ctx: RenderCtx, frag: DocumentFragment, base: Rendered): Rendered {
  const s = ctx.settings;
  const set = ORNAMENT_SETS[s.ornaments] || ORNAMENT_SETS.classic;
  const lang = ctx.meta.language || 'en';
  const fm = splitFrontMatter(sec.content);
  const numbered = sec.kind === 'chapter';
  const flow = processFlow(frag, ctx, sec, set, numbered);
  const titleHtml = fm.data.title ? renderInline(fmString(fm.data.title), lang) : flow.leadTitle ?? escapeHtml(sec.title || 'Untitled');
  const sub = fm.data.subtitle ? renderInline(fmString(fm.data.subtitle), lang) : flow.leadSub;
  const kind = sec.kind === 'about' ? 'about' : numbered ? 'chapter' : 'section';
  const op = opener(kind, titleHtml, sub, set, s, sec.id);
  const own: TocEntry = { id: sec.id, kind: sec.kind === 'about' ? 'back' : numbered ? 'chapter' : 'section', title: titleHtml, plain: textOf(titleHtml) };
  return { ...base, opener: op, blocks: flow.blocks, notes: flow.notes, toc: [own, ...flow.toc], rh: textOf(titleHtml) };
}
