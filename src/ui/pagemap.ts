import type { BookLayout } from '../typeset/book.ts';
import { fold, isWordChar, lineOf, lineStart, nearest, normSource, sourceOffset } from '../md/sourcemap.ts';
import { splitFrontMatter } from '../md/frontmatter.ts';

// The typeset pages ↔ the Markdown source: which source a selection on a page
// came from, where a passage of source is set on the pages, and which source
// line sits at a point of the page view (for linked scrolling). Blocks carry
// their first source line in data-line; inside a block, letters are matched.

/** Text that is set but not written: note numbers, heading numbers, chapter labels, index marks, maths sources. */
const UNWRITTEN = '.fn-ref, .fn-num, .h-num, .idx, .cap-label, [data-label], annotation';

export interface Block { el: HTMLElement; line: number }

const cache = new WeakMap<object, Map<string, Block[]>>();

/** Every source-mapped block of a section's pages, in page order (page-bottom notes left out). */
export function sectionBlocks(book: BookLayout, sectionId: string): Block[] {
  let bySec = cache.get(book.pageRefs);
  if (!bySec) { bySec = new Map(); cache.set(book.pageRefs, bySec); }
  let list = bySec.get(sectionId);
  if (!list) {
    list = [];
    for (const r of book.pageRefs) {
      if (r.sectionId !== sectionId || r.blank) continue;
      for (const el of Array.from(r.page.querySelectorAll<HTMLElement>('.pg-content [data-line]'))) {
        if (el.closest('.fn, .endnotes')) continue;
        list.push({ el, line: Number(el.dataset.line) });
      }
    }
    bySec.set(sectionId, list);
  }
  return list;
}

/** The outermost elements set from the block that starts on `line` (more than one when it runs over a page). */
export function blockRoots(blocks: Block[], line: number): HTMLElement[] {
  const same = blocks.filter((b) => b.line === line).map((b) => b.el);
  return same.filter((el) => !same.some((o) => o !== el && o.contains(el)));
}

/** The block a source line belongs to: the last one starting at or before it. */
export function blockLineFor(blocks: Block[], line: number): number | null {
  let best: number | null = null;
  for (const b of blocks) if (b.line <= line && (best === null || b.line > best)) best = b.line;
  return best;
}

export interface DomNorm { text: string; at: { node: Text; off: number }[] }

/** The letters and digits set in some elements, with the text node and offset of each. */
export function domNorm(roots: Element[]): DomNorm {
  let text = '';
  const at: DomNorm['at'] = [];
  for (const root of roots) {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      const t = walker.currentNode as Text;
      if (t.parentElement?.closest(UNWRITTEN)) continue;
      const d = t.data;
      for (let i = 0; i < d.length; i++) {
        if (!isWordChar(d[i])) continue;
        text += fold(d[i]);
        at.push({ node: t, off: i });
      }
    }
  }
  return { text, at };
}

const pageOf = (n: Node): HTMLElement | null => (n.nodeType === Node.ELEMENT_NODE ? n as Element : n.parentElement)?.closest('.page') ?? null;

/**
 * Where a passage of a section's source is set on the pages: the exact text
 * when the letters can be matched, else the block (paragraph, premise…) it is in.
 */
export function locateSource(book: BookLayout, sectionId: string, src: string, a: number, b: number): { range: Range | null; blocks: HTMLElement[] } {
  const blocks = sectionBlocks(book, sectionId);
  const line = blockLineFor(blocks, lineOf(src, a));
  if (line === null) return { range: null, blocks: [] };
  const roots = blockRoots(blocks, line);
  const norm = normSource(src, lineStart(src, line), Math.min(src.length, b + 200));
  let n = 0;
  let m = 0;
  for (const p of norm.pos) { if (p < a) n++; else if (p < b) m++; }
  if (!m) return { range: null, blocks: roots };
  const want = norm.text.slice(n, n + m);
  const dom = domNorm(roots);
  const i = nearest(dom.text, want, n);
  if (i < 0) return { range: null, blocks: roots };
  const range = document.createRange();
  range.setStart(dom.at[i].node, dom.at[i].off);
  const last = dom.at[i + m - 1];
  range.setEnd(last.node, last.off + 1);
  return { range, blocks: roots };
}

interface Point { sectionId: string; offset: number }

/** The source offset of a point on a page (a selection end, a click). */
export function pointToSource(book: BookLayout, source: (id: string) => string | undefined, node: Node, off: number, side: 'start' | 'end', punct = false): Point | null {
  const page = pageOf(node);
  const sectionId = page?.dataset.section;
  const src = sectionId ? source(sectionId) : undefined;
  if (!page || !sectionId || src === undefined) return null;
  const blocks = sectionBlocks(book, sectionId);
  const el = (node.nodeType === Node.ELEMENT_NODE ? node as Element : node.parentElement);
  const blockEl = el?.closest<HTMLElement>('.pg-content [data-line]');
  const block = blockEl && !blockEl.closest('.fn, .endnotes') ? blocks.find((b) => b.el === blockEl) : undefined;
  const here = document.createRange();
  try { here.setStart(node, off); } catch { return null; }
  here.collapse(true);
  if (block) {
    const roots = blockRoots(blocks, block.line);
    const dom = domNorm(roots);
    let n = 0;
    while (n < dom.at.length && here.comparePoint(dom.at[n].node, dom.at[n].off) < 0) n++;
    const whole = side === 'start' ? n === 0 : n >= dom.at.length;
    return { sectionId, offset: sourceOffset(src, lineStart(src, block.line), n, side, { punct, whole }) };
  }
  // Outside the text (a chapter title, a running head, a note): the nearest block in the selection.
  const bodyStart = lineStart(src, splitFrontMatter(src).lines);
  if (side === 'start') {
    if (el?.closest('.opener') || !blocks.length) return { sectionId, offset: bodyStart };
    const next = blocks.find((b) => here.comparePoint(b.el, 0) >= 0);
    return { sectionId, offset: next ? lineStart(src, next.line) : src.length };
  }
  const prev = [...blocks].reverse().find((b) => here.comparePoint(b.el, 0) < 0);
  if (!prev) return { sectionId, offset: bodyStart };
  const later = blocks.find((b) => b.line > prev.line);
  return { sectionId, offset: (later ? src.slice(0, lineStart(src, later.line)) : src).replace(/\s+$/, '').length };
}

/** The Markdown a selection on the pages was set from, or null when it is not from the text. */
export function selectionToSource(book: BookLayout, source: (id: string) => string | undefined, order: string[], range: Range): string | null {
  const shown = range.toString();
  const lead = /^[^\p{L}\p{N}]*/u.exec(shown)![0];
  const trail = /[^\p{L}\p{N}]*$/u.exec(shown)![0];
  const a = pointToSource(book, source, range.startContainer, range.startOffset, 'start', /\S/.test(lead));
  const b = pointToSource(book, source, range.endContainer, range.endOffset, 'end', /\S/.test(trail));
  if (!a || !b) return null;
  if (a.sectionId === b.sectionId) {
    const src = source(a.sectionId)!;
    return b.offset > a.offset ? src.slice(a.offset, b.offset) : null;
  }
  const i = order.indexOf(a.sectionId);
  const j = order.indexOf(b.sectionId);
  if (i < 0 || j < i) return null;
  const parts = [source(a.sectionId)!.slice(a.offset)];
  for (const id of order.slice(i + 1, j)) {
    const s = source(id);
    if (s !== undefined) parts.push(s.slice(lineStart(s, splitFrontMatter(s).lines)));
  }
  const last = source(b.sectionId)!;
  parts.push(last.slice(lineStart(last, splitFrontMatter(last).lines), b.offset));
  return parts.map((p) => p.trim()).filter(Boolean).join('\n\n');
}

/** Height of a block that may run over pages, and the y (in the viewport) of a fraction of it. */
function spanOf(roots: HTMLElement[]): { rects: DOMRect[]; total: number } {
  const rects = roots.map((r) => r.getBoundingClientRect());
  return { rects, total: rects.reduce((s, r) => s + r.height, 0) };
}

/** Viewport y where a (fractional) source line of a section is set, or null if nothing of it is. */
export function yForLine(book: BookLayout, sectionId: string, lineF: number): number | null {
  const blocks = sectionBlocks(book, sectionId);
  if (!blocks.length) return null;
  const line = blockLineFor(blocks, Math.floor(lineF));
  if (line === null) return null; // above the first block: the opener
  const next = blocks.find((b) => b.line > line)?.line ?? line + 1;
  const f = Math.max(0, Math.min(1, (lineF - line) / (next - line)));
  const { rects, total } = spanOf(blockRoots(blocks, line));
  let want = f * total;
  for (const r of rects) {
    if (want <= r.height || r === rects[rects.length - 1]) return r.top + Math.min(want, r.height);
    want -= r.height;
  }
  return null;
}

/** The (fractional) source line set at viewport height y on a page of a section; 0 above its text. */
export function lineAtY(book: BookLayout, sectionId: string, y: number): number {
  const blocks = sectionBlocks(book, sectionId);
  // Blocks are in page order, so their tops rise: find the last one starting above y.
  let lo = 0;
  let hi = blocks.length - 1;
  let hit = -1;
  while (lo <= hi) {
    const mid = (lo + hi) >> 1;
    if (blocks[mid].el.getBoundingClientRect().top <= y) { hit = mid; lo = mid + 1; } else hi = mid - 1;
  }
  if (hit < 0) return 0;
  const line = blocks[hit].line;
  const next = blocks.find((b) => b.line > line)?.line ?? line + 1;
  const { rects, total } = spanOf(blockRoots(blocks, line));
  let done = 0;
  for (const r of rects) {
    if (y < r.bottom || r === rects[rects.length - 1]) { done += Math.max(0, Math.min(r.height, y - r.top)); break; }
    done += r.height;
  }
  return line + (total > 0 ? Math.min(1, done / total) : 0) * (next - line);
}
