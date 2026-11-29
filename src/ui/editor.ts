import type { Section } from '../model/types.ts';
import { h } from './dom.ts';
import { KINDS } from '../model/defaults.ts';
import { symbolBefore } from '../model/symbols.ts';

// The writing surface: a native <textarea>. It is the fastest and most robust
// editor a browser has — native undo, spellcheck, dictation and IME — and it
// keeps typing latency at zero on old hardware. Markdown helpers below use
// execCommand('insertText') so every change stays on the undo stack.

export interface EditorOptions {
  onInput: () => void;
  onCursor: () => void;
  onImage: (file: File) => Promise<string | null>;
  onShortcut: (key: string, e: KeyboardEvent) => boolean;
}

export class Editor {
  readonly el: HTMLElement;
  readonly ta: HTMLTextAreaElement;
  private hint: HTMLElement;
  sectionId: string | null = null;
  private opts: EditorOptions;
  private flashLayer: HTMLElement;
  private flashInner: HTMLElement;
  private geo: { key: string; tops: number[] } | null = null;
  private version = 0;
  /** When the writer last scrolled, typed or clicked here (programmatic scrolling does not count). */
  touchedAt = 0;

  constructor(opts: EditorOptions) {
    this.opts = opts;
    this.ta = h('textarea', {
      class: 'editor-ta', spellcheck: 'true', autocapitalize: 'sentences', 'aria-label': 'Manuscript',
      placeholder: 'Begin writing…',
    }) as HTMLTextAreaElement;
    this.hint = h('div', { class: 'editor-hint' });
    this.flashInner = h('div', { class: 'editor-flash-in' });
    this.flashLayer = h('div', { class: 'editor-flash', 'aria-hidden': 'true' }, this.flashInner);
    this.el = h('div', { class: 'editor' }, this.hint, h('div', { class: 'editor-scroll' }, this.ta, this.flashLayer));
    this.ta.addEventListener('input', (e) => { this.version++; this.symbolOnInput(e as InputEvent); opts.onInput(); });
    for (const ev of ['wheel', 'touchstart', 'pointerdown', 'keydown']) this.ta.addEventListener(ev, () => { this.touchedAt = performance.now(); }, { passive: true });
    this.ta.addEventListener('scroll', () => { this.flashInner.style.transform = `translateY(${-this.ta.scrollTop}px)`; }, { passive: true });
    this.ta.addEventListener('keydown', (e) => this.onKey(e));
    for (const ev of ['keyup', 'pointerup', 'select']) this.ta.addEventListener(ev, () => opts.onCursor());
    this.ta.addEventListener('scroll', () => opts.onCursor(), { passive: true });
    this.ta.addEventListener('paste', (e) => this.onPaste(e));
    this.ta.addEventListener('drop', (e) => this.onDrop(e));
  }

  load(s: Section): void {
    this.version++;
    this.flashInner.replaceChildren();
    this.sectionId = s.id;
    this.ta.value = s.content;
    const info = KINDS[s.kind];
    this.hint.textContent = info.hint;
    this.hint.hidden = !info.hint;
    this.el.dataset.kind = s.kind;
    this.ta.spellcheck = s.kind !== 'bibliography';
    this.ta.placeholder = s.kind === 'toc' ? 'Nothing to write here — the contents are generated for you. (Add front matter with “title:” to rename the page.)'
      : s.kind === 'chapter' || s.kind === 'section' ? 'Begin writing…\n\nMarkdown works: *italic*, **bold**, > quotes, - lists, [^1] footnotes, and --- for a scene break.'
      : 'Write here…';
    const c = s.cursor;
    requestAnimationFrame(() => {
      if (c) {
        const len = this.ta.value.length;
        this.ta.setSelectionRange(Math.min(c.start, len), Math.min(c.end, len));
        this.ta.scrollTop = c.scroll;
      } else {
        this.ta.setSelectionRange(0, 0);
        this.ta.scrollTop = 0;
      }
    });
  }

  get value(): string { return this.ta.value; }
  get cursor() { return { start: this.ta.selectionStart, end: this.ta.selectionEnd, scroll: this.ta.scrollTop }; }

  /** Line number (0-based) of the caret. */
  caretLine(): number {
    const v = this.ta.value;
    const end = this.ta.selectionStart;
    let n = 0;
    for (let i = v.indexOf('\n'); i !== -1 && i < end; i = v.indexOf('\n', i + 1)) n++;
    return n;
  }

  goToLine(line: number, focus = true): void {
    const v = this.ta.value;
    let pos = 0;
    for (let i = 0; i < line; i++) {
      const nl = v.indexOf('\n', pos);
      if (nl === -1) break;
      pos = nl + 1;
    }
    this.revealRange(pos, pos, { focus });
  }

  /** A hidden copy of the textarea, laid out exactly like it, for measuring where text falls. */
  private mirror(): HTMLElement {
    const cs = getComputedStyle(this.ta);
    const m = h('div', { class: 'editor-measure' });
    const props = ['fontFamily', 'fontSize', 'fontWeight', 'fontStyle', 'fontVariant', 'fontFeatureSettings', 'fontVariantLigatures', 'lineHeight', 'letterSpacing', 'wordSpacing', 'textIndent', 'textTransform',
      'paddingTop', 'paddingRight', 'paddingBottom', 'paddingLeft', 'tabSize', 'wordBreak', 'overflowWrap', 'hyphens'] as const;
    for (const p of props) (m.style as any)[p] = cs[p];
    Object.assign(m.style, { boxSizing: 'border-box', width: `${this.ta.clientWidth}px`, whiteSpace: 'pre-wrap', border: '0' });
    document.body.appendChild(m);
    return m;
  }

  /**
   * Top (in the textarea's scrolled content) of every source line, and the end of the last.
   * A line's wrapped height depends only on its own text, so heights are kept by text and
   * only lines not seen before are measured: typing measures one line, a paste only its own.
   */
  private heights = new Map<string, number>();
  private heightsKey = '';
  private lineTops(): number[] {
    const cs = getComputedStyle(this.ta);
    const width = this.ta.clientWidth;
    const key = `${this.version}|${this.ta.value.length}|${width}|${cs.fontSize}`;
    if (this.geo?.key === key) return this.geo.tops;
    const metrics = `${width}|${cs.font}|${cs.letterSpacing}|${cs.paddingLeft}|${cs.paddingRight}|${cs.tabSize}`;
    if (metrics !== this.heightsKey) { this.heights.clear(); this.heightsKey = metrics; }
    const lines = this.ta.value.split('\n');
    if (this.heights.size > lines.length * 3 + 1000) this.heights.clear(); // forget lines long gone
    const missing = [...new Set(lines.filter((l) => !this.heights.has(l)))];
    if (missing.length) {
      const m = this.mirror();
      Object.assign(m.style, { paddingTop: '0', paddingBottom: '0' });
      const divs = missing.map((l) => { const d = document.createElement('div'); d.textContent = l || '\u200b'; return d; });
      m.append(...divs);
      divs.forEach((d, i) => this.heights.set(missing[i], d.getBoundingClientRect().height));
      m.remove();
    }
    const tops = new Array<number>(lines.length + 1);
    let y = parseFloat(cs.paddingTop) || 0;
    for (let i = 0; i < lines.length; i++) { tops[i] = y; y += this.heights.get(lines[i])!; }
    tops[lines.length] = y;
    this.geo = { key, tops };
    return tops;
  }

  /** The source line at the top of the view, with the fraction of it scrolled past. */
  topLine(): number {
    const tops = this.lineTops();
    const y = this.ta.scrollTop;
    let lo = 0;
    let hi = tops.length - 2;
    if (hi < 0 || y <= tops[0]) return 0;
    while (lo < hi) {
      const mid = (lo + hi + 1) >> 1;
      if (tops[mid] <= y) lo = mid; else hi = mid - 1;
    }
    const span = tops[lo + 1] - tops[lo];
    return lo + (span > 0 ? Math.min(1, (y - tops[lo]) / span) : 0);
  }

  /** Scrolls so a (fractional) source line is at the top of the view. */
  scrollToLine(lineF: number): void {
    const tops = this.lineTops();
    const i = Math.max(0, Math.min(tops.length - 2, Math.floor(lineF)));
    const y = lineF <= 0 ? 0 : tops[i] + (tops[i + 1] - tops[i]) * Math.min(1, lineF - i);
    if (Math.abs(this.ta.scrollTop - y) > 1) this.ta.scrollTop = y;
  }

  /** Where the text between two offsets falls, in the textarea's scrolled content. */
  private rangeRects(a: number, b: number): DOMRect[] {
    const v = this.ta.value;
    const m = this.mirror();
    const span = h('span', null, v.slice(a, b) || '\u200b');
    m.append(document.createTextNode(v.slice(0, a)), span, document.createTextNode(v.slice(b, b + 1)));
    const base = m.getBoundingClientRect();
    const rects = Array.from(span.getClientRects()).filter((r) => r.width > 0 || a === b)
      .map((r) => new DOMRect(r.left - base.left, r.top - base.top, r.width, r.height));
    m.remove();
    return rects;
  }

  /** Whether the line holding an offset is on screen. */
  inView(offset: number): boolean {
    const r = this.rangeRects(offset, offset)[0];
    return !!r && r.top >= this.ta.scrollTop && r.bottom <= this.ta.scrollTop + this.ta.clientHeight;
  }

  /** Selects a passage, scrolls it to about a third of the way down and, if asked, flashes it. */
  revealRange(a: number, b: number, opts: { focus?: boolean; flash?: boolean } = {}): void {
    if (opts.focus !== false) this.ta.focus({ preventScroll: true });
    this.ta.setSelectionRange(a, b);
    const rects = this.rangeRects(a, b);
    if (!rects.length) return;
    const top = rects[0].top;
    const bottom = rects[rects.length - 1].bottom;
    const h3 = this.ta.clientHeight / 3;
    this.ta.scrollTop = Math.max(0, bottom - top > h3 * 2 ? top - 24 : top - h3);
    this.flashInner.style.transform = `translateY(${-this.ta.scrollTop}px)`;
    if (opts.flash && b > a) this.flash(rects);
  }

  private flash(rects: DOMRect[]): void {
    this.flashInner.replaceChildren(...rects.map((r) => {
      const d = h('div', { class: 'sw-flash' });
      Object.assign(d.style, { left: `${r.left - 2}px`, top: `${r.top}px`, width: `${r.width + 4}px`, height: `${r.height}px` });
      d.addEventListener('animationend', () => d.remove());
      return d;
    }));
  }

  focus(): void { this.ta.focus({ preventScroll: true }); }

  insert(text: string): void {
    this.ta.focus();
    if (!document.execCommand('insertText', false, text)) {
      this.ta.setRangeText(text, this.ta.selectionStart, this.ta.selectionEnd, 'end');
      this.opts.onInput();
    }
  }

  /** Commands for on-screen keys: a phone keyboard has no Tab or ⌘. */
  command(cmd: 'indent' | 'outdent' | 'bold' | 'italic' | 'note' | 'index'): void {
    if (cmd === 'indent' || cmd === 'outdent') {
      const e = { shiftKey: cmd === 'outdent', preventDefault() {} } as KeyboardEvent;
      if (!this.indentList(e)) this.shiftLines(e.shiftKey);
    } else if (cmd === 'bold') this.wrap('**', '**', 'bold');
    else if (cmd === 'italic') this.wrap('*', '*', 'italic');
    else if (cmd === 'note') this.wrap('^[', ']', 'Note.');
    else this.markIndex();
  }

  /**
   * \forall + space → ∀ for keyboards that report no key (iOS predictive text,
   * Android): the name is replaced once the space or punctuation is in. The
   * keydown path normally gets there first, leaving nothing to do here.
   */
  private replacing = false;
  private symbolOnInput(e: InputEvent): void {
    if (this.replacing || e.inputType !== 'insertText' || !e.data || e.data.length !== 1 || /[A-Za-z]/.test(e.data)) return;
    const pos = this.ta.selectionStart;
    if (pos !== this.ta.selectionEnd || this.ta.value[pos - 1] !== e.data) return;
    const sym = symbolBefore(this.ta.value, pos - 1);
    if (!sym) return;
    this.replacing = true;
    try {
      this.ta.setSelectionRange(sym.start, pos);
      this.insert(sym.prefix && e.data === ' ' ? sym.char : sym.char + e.data);
    } finally { this.replacing = false; }
  }

  private wrap(before: string, after = before, placeholder = ''): void {
    const { selectionStart: a, selectionEnd: b, value } = this.ta;
    const sel = value.slice(a, b);
    if (sel.startsWith(before) && sel.endsWith(after) && sel.length >= before.length + after.length) {
      this.insert(sel.slice(before.length, sel.length - after.length));
      return;
    }
    if (value.slice(a - before.length, a) === before && value.slice(b, b + after.length) === after) {
      this.ta.setSelectionRange(a - before.length, b + after.length);
      this.insert(sel);
      this.ta.setSelectionRange(a - before.length, b - before.length);
      return;
    }
    const inner = sel || placeholder;
    this.insert(before + inner + after);
    this.ta.setSelectionRange(a + before.length, a + before.length + inner.length);
  }

  private onKey(e: KeyboardEvent): void {
    const mod = e.metaKey || e.ctrlKey;
    // \forall + space → ∀ (LaTeX names for logic and philosophy symbols)
    if (!mod && !e.altKey && !e.isComposing && (e.key === 'Enter' || e.key === 'Tab' || (e.key.length === 1 && !/[A-Za-z]/.test(e.key))) && this.ta.selectionStart === this.ta.selectionEnd) {
      const sym = symbolBefore(this.ta.value, this.ta.selectionStart);
      if (sym) {
        this.ta.setSelectionRange(sym.start, this.ta.selectionStart);
        this.insert(sym.char);
        if (sym.prefix && e.key === ' ') { e.preventDefault(); return; }
      }
    }
    if (mod && !e.altKey) {
      const k = e.key.toLowerCase();
      if (k === 'b' && !e.shiftKey) { e.preventDefault(); this.wrap('**', '**', 'bold'); return; }
      if (k === 'i' && !e.shiftKey) { e.preventDefault(); this.wrap('*', '*', 'italic'); return; }
      if (k === 'n' && e.shiftKey) { e.preventDefault(); this.wrap('^[', ']', 'Note.'); return; } // inline footnote
      if (k === 'x' && e.shiftKey) { e.preventDefault(); this.markIndex(); return; }
      if (k === 'k' && !e.shiftKey) {
        e.preventDefault();
        const { selectionStart: a, selectionEnd: b, value } = this.ta;
        const text = value.slice(a, b) || 'link text';
        this.insert(`[${text}](https://)`);
        const urlStart = a + text.length + 3;
        this.ta.setSelectionRange(urlStart, urlStart + 8);
        return;
      }
    }
    if (this.opts.onShortcut(e.key, e)) return;
    if (e.key === 'Enter' && !e.shiftKey && !mod && !e.isComposing) this.continueList(e);
    else if (e.key === 'Tab' && !mod && !e.altKey) this.indentList(e) || this.indentLines(e);
  }

  private currentLine(): { start: number; text: string } {
    const v = this.ta.value;
    const pos = this.ta.selectionStart;
    const start = v.lastIndexOf('\n', pos - 1) + 1;
    return { start, text: v.slice(start, pos) };
  }

  private continueList(e: KeyboardEvent): void {
    if (this.ta.selectionStart !== this.ta.selectionEnd) return;
    const { start, text } = this.currentLine();
    const m = /^(\s*)(?:([-*+])|(\d+)([.)]))(\s+)(\[[ xX]\]\s+)?(.*)$/.exec(text) || /^(\s*)(>)(\s?)(.*)$/.exec(text);
    if (!m) return;
    e.preventDefault();
    if (m[2] === '>') {
      if (!m[4]?.trim()) { this.ta.setSelectionRange(start, this.ta.selectionStart); this.insert(''); return; }
      this.insert(`\n${m[1]}> `);
      return;
    }
    const [, indent, bullet, num, delim, space, task, rest] = m;
    if (!rest.trim() && !task) {
      // An empty item ends the list.
      this.ta.setSelectionRange(start, this.ta.selectionStart);
      this.insert('');
      return;
    }
    const marker = bullet ? bullet : `${Number(num) + 1}${delim}`;
    this.insert(`\n${indent}${marker}${space}${task ? '[ ] ' : ''}`);
  }

  /** Marks the selection for the index: "Plato" → "Plato{^Plato}"; with no selection, an empty mark to fill in. */
  private markIndex(): void {
    const { selectionStart: a, selectionEnd: b, value } = this.ta;
    const term = value.slice(a, b).trim().replace(/[{}\n]/g, ' ');
    this.ta.setSelectionRange(b, b);
    this.insert(`{^${term}}`);
    if (!term) this.ta.setSelectionRange(b + 2, b + 2);
  }

  /** Tab indents the line (or every selected line) with a tab; ⇧Tab takes one indent away. */
  private indentLines(e: KeyboardEvent): void {
    e.preventDefault();
    const { selectionStart: a, selectionEnd: b, value: v } = this.ta;
    if (a === b && !e.shiftKey && v.slice(v.lastIndexOf('\n', a - 1) + 1, a).trim()) { this.insert('\t'); return; }
    this.shiftLines(e.shiftKey);
  }

  /** Indents (or outdents) the caret's line, or every selected line, by one tab. */
  private shiftLines(out: boolean): void {
    const { selectionStart: a, selectionEnd: b, value: v } = this.ta;
    const start = v.lastIndexOf('\n', a - 1) + 1;
    const end = b > a && v[b - 1] === '\n' ? b - 1 : Math.max(b, v.indexOf('\n', b) < 0 ? v.length : v.indexOf('\n', b));
    const before = v.slice(start, end);
    const after = before.split('\n').map((l) => (out ? l.replace(/^(\t| {1,4})/, '') : `\t${l}`)).join('\n');
    if (after === before) return;
    this.ta.setSelectionRange(start, end);
    this.insert(after);
    if (a === b) { const pos = Math.max(start, a + after.length - before.length); this.ta.setSelectionRange(pos, pos); }
    else this.ta.setSelectionRange(start, start + after.length);
  }

  private indentList(e: KeyboardEvent): boolean {
    const { start, text } = this.currentLine();
    if (!/^\s*([-*+]|\d+[.)])\s/.test(text + this.ta.value.slice(this.ta.selectionStart, this.ta.selectionStart + 3))) return false;
    e.preventDefault();
    const pos = this.ta.selectionStart;
    if (e.shiftKey) {
      const lead = /^( {1,2}|\t)/.exec(this.ta.value.slice(start));
      if (!lead) return true;
      this.ta.setSelectionRange(start, start + lead[0].length);
      this.insert('');
      this.ta.setSelectionRange(pos - lead[0].length, pos - lead[0].length);
    } else {
      this.ta.setSelectionRange(start, start);
      this.insert('  ');
      this.ta.setSelectionRange(pos + 2, pos + 2);
    }
    return true;
  }

  private async onPaste(e: ClipboardEvent): Promise<void> {
    const file = Array.from(e.clipboardData?.files || []).find((f) => f.type.startsWith('image/'));
    if (!file) return;
    e.preventDefault();
    const md = await this.opts.onImage(file);
    if (md) this.insert(md);
  }

  private async onDrop(e: DragEvent): Promise<void> {
    const files = Array.from(e.dataTransfer?.files || []).filter((f) => f.type.startsWith('image/') || /\.(bib|md|markdown|txt|tex)$/i.test(f.name));
    if (!files.length) return;
    e.preventDefault();
    // A dropped .bib, .md or .txt file is inserted as text; images become figures.
    for (const f of files) {
      const md = f.type.startsWith('image/') ? await this.opts.onImage(f) : await f.text();
      if (md) this.insert(md);
    }
  }
}
