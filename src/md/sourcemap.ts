// Maps typeset text back to Markdown source and the other way. Both sides are
// reduced to their letters and digits (lower-cased): smart quotes, dashes,
// hyphenation, emphasis marks, list markers and link targets drop out, so the
// n-th letter of a paragraph on the page is the n-th letter of its source.

const WORD = /[\p{L}\p{N}]/u;

/** Source that prints nothing in the paragraph itself: images, link targets, index marks, notes, tags, labels. */
const SKIP = /!\[[^\]\n]*\]\([^)\n]*\)|\]\([^)\n]*\)|\{\^[^{}\n]+\}|\[\^[^\]\s]+\]:?|\^\[(?:[^[\]\n]|\[[^\]\n]*\])*\]|<!--[\s\S]*?-->|<\/?[A-Za-z][\w-]*(?:\s[^>\n]*)?\/?>|\{#[\w:.-]+\}/g;
/** What opens a line without printing: quote marks, list markers, task boxes, heading hashes. */
const LEAD = /^[ \t]*(?:>[ \t]?)*(?:(?:[-*+]|\d{1,9}[.)])[ \t]+(?:\[[ xX]\][ \t]+)?|#{1,6}[ \t]+)?/;

export const isWordChar = (c: string): boolean => WORD.test(c);
export const fold = (c: string): string => { const l = c.toLowerCase(); return l.length === 1 ? l : c; };

export interface Norm {
  /** The letters and digits, lower-cased. */
  text: string;
  /** Source offset of each character of `text`. */
  pos: number[];
}

/** The printing letters and digits of `src` between `from` and `to`, with where each came from. */
export function normSource(src: string, from = 0, to = src.length): Norm {
  const part = src.slice(from, to);
  const skip = new Uint8Array(part.length);
  for (const m of part.matchAll(SKIP)) skip.fill(1, m.index!, m.index! + m[0].length);
  for (let i = 0; i <= part.length; i = part.indexOf('\n', i) + 1) {
    if (i > 0 || from === 0 || src[from - 1] === '\n') {
      const lead = LEAD.exec(part.slice(i, i + 40))![0].length;
      skip.fill(1, i, i + lead);
    }
    if (part.indexOf('\n', i) < 0) break;
  }
  let text = '';
  const pos: number[] = [];
  for (let i = 0; i < part.length; i++) {
    if (skip[i] || !WORD.test(part[i])) continue;
    text += fold(part[i]);
    pos.push(from + i);
  }
  return { text, pos };
}

/** Offset where (0-based) `line` starts. */
export function lineStart(src: string, line: number): number {
  let p = 0;
  for (let i = 0; i < line; i++) {
    const nl = src.indexOf('\n', p);
    if (nl < 0) return src.length;
    p = nl + 1;
  }
  return p;
}

/** 0-based line of an offset. */
export function lineOf(src: string, offset: number): number {
  let n = 0;
  for (let i = src.indexOf('\n'); i !== -1 && i < offset; i = src.indexOf('\n', i + 1)) n++;
  return n;
}

/** Index of the occurrence of `want` in `text` closest to `near`, or -1. */
export function nearest(text: string, want: string, near: number): number {
  if (!want) return -1;
  if (text.startsWith(want, near)) return near;
  const after = text.indexOf(want, Math.max(0, near));
  const before = near > 0 ? text.lastIndexOf(want, near - 1) : -1;
  if (after < 0) return before;
  if (before < 0) return after;
  return near - before <= after - near ? before : after;
}

const MARKUP = /[*_~`]/;
const PUNCT = /[^\s\p{L}\p{N}]/u;

/**
 * Where the n-th printing character of a block falls in the source. `side`
 * says whether this opens or closes a selection: an opening point reaches back
 * over emphasis marks (and over punctuation when the selection takes some), a
 * closing point forward. `whole` takes the block's line start or end.
 */
export function sourceOffset(src: string, blockStart: number, n: number, side: 'start' | 'end', opts: { punct?: boolean; whole?: boolean } = {}): number {
  const norm = normSource(src, blockStart);
  const lineEnd = (p: number) => { const nl = src.indexOf('\n', p); return nl < 0 ? src.length : nl; };
  if (side === 'start') {
    if (n <= 0 || opts.whole) return blockStart;
    let p = n < norm.pos.length ? norm.pos[n] : src.length;
    while (p > blockStart && (MARKUP.test(src[p - 1]) || (opts.punct && PUNCT.test(src[p - 1])))) p--;
    return p;
  }
  if (n <= 0) return blockStart;
  let p = norm.pos[Math.min(n, norm.pos.length) - 1] + 1;
  if (opts.whole) return Math.max(p, lineEnd(p));
  const end = lineEnd(p);
  while (p < end && (MARKUP.test(src[p]) || (opts.punct && PUNCT.test(src[p])))) p++;
  return p;
}
