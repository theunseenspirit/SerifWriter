import { h, iconButton } from './dom.ts';
import type { BookLayout, PageRef } from '../typeset/book.ts';
import { lineAtY, locateSource, pointToSource, selectionToSource, yForLine } from './pagemap.ts';

// The live page preview. Pages are real-size DOM scaled with a transform (no
// relayout), and offscreen pages use content-visibility so only the visible
// few are ever painted.

export interface PreviewOptions {
  /** A click on a page: the source line of the block, and the exact offset when it can be told. */
  onJump: (sectionId: string, line: number, offset: number | null) => void;
  onZoom: (zoom: number, spread: boolean) => void;
  /** Linked scrolling switched on or off. */
  onLink: (linked: boolean) => void;
  /** The pages were scrolled by the reader. */
  onUserScroll: () => void;
  /** A section's Markdown, and the book's order of sections. */
  source: (sectionId: string) => string | undefined;
  order: () => string[];
}

export class Preview {
  readonly el: HTMLElement;
  readonly scroller: HTMLElement;
  readonly view: HTMLElement;
  private status: HTMLElement;
  private zoomLabel: HTMLElement;
  private book: BookLayout | null = null;
  zoom = 0; // 0 = fit
  spread = false;
  private pageWpx = 576;
  private lastUserScroll = 0;
  /** When the reader last touched, clicked or wheeled the pages (programmatic scrolling does not count). */
  touchedAt = 0;
  private programmatic = false;
  private ro: ResizeObserver;
  private opts: PreviewOptions;
  private flashLayer: HTMLElement;
  private linkBtn: HTMLElement;
  /** Whether the pages scroll with the editor (and the editor with them). */
  linked = true;
  private onCopy = (e: ClipboardEvent) => this.copySource(e);

  constructor(opts: PreviewOptions) {
    this.opts = opts;
    this.view = h('div', { class: 'sw-book pv-root' });
    this.flashLayer = h('div', { class: 'pv-flash', 'aria-hidden': 'true' });
    this.scroller = h('div', { class: 'pv-scroll' }, h('div', { class: 'pv-pad' }, this.view, this.flashLayer));
    this.status = h('span', { class: 'pv-status' });
    this.zoomLabel = h('button', { class: 'btn pv-zoom-label', type: 'button', title: 'Fit to width' }, 'Fit');
    this.zoomLabel.addEventListener('click', () => this.setZoom(0));
    this.linkBtn = iconButton('link', 'Scroll the pages with the editor', () => this.setLinked(!this.linked));
    this.linkBtn.setAttribute('aria-pressed', 'true');
    this.linkBtn.classList.add('on', 'pv-link');
    const spreadBtn = iconButton('spread', 'Two-page spreads', () => { this.spread = !this.spread; spreadBtn.classList.toggle('on', this.spread); this.apply(); this.opts.onZoom(this.zoom, this.spread); });
    this.el = h('section', { class: 'preview', 'aria-label': 'Page preview' },
      h('div', { class: 'pv-bar' },
        this.status,
        h('div', { class: 'pv-tools' },
          iconButton('zoomout', 'Zoom out', () => this.step(-1)),
          this.zoomLabel,
          iconButton('zoomin', 'Zoom in', () => this.step(1)),
          spreadBtn, this.linkBtn)),
      this.scroller);
    (this as any).spreadBtn = spreadBtn;
    this.scroller.addEventListener('scroll', () => {
      if (!this.programmatic) this.lastUserScroll = performance.now();
      this.updateStatus();
      if (!this.programmatic && this.touchedAt > performance.now() - 1500) this.opts.onUserScroll();
    }, { passive: true });
    this.view.addEventListener('click', (e) => this.onClick(e));
    for (const ev of ['pointerdown', 'wheel', 'touchstart']) this.scroller.addEventListener(ev, () => { this.touchedAt = performance.now(); }, { passive: true });
    this.ro = new ResizeObserver(() => { if (this.zoom === 0) this.apply(); });
    this.ro.observe(this.scroller);
    document.addEventListener('copy', this.onCopy);
  }

  setLinked(on: boolean, notify = true): void {
    this.linked = on;
    this.linkBtn.classList.toggle('on', on);
    this.linkBtn.setAttribute('aria-pressed', String(on));
    this.linkBtn.title = on ? 'Pages scroll with the editor — click to unlink' : 'Scroll the pages with the editor';
    if (notify) this.opts.onLink(on);
  }

  attach(book: BookLayout): void {
    this.book = book;
  }

  destroy(): void { this.ro.disconnect(); document.removeEventListener('copy', this.onCopy); }

  setPageSize(wIn: number, _hIn: number): void {
    this.pageWpx = wIn * 96;
    this.apply();
  }

  setView(zoom: number, spread: boolean): void {
    this.zoom = zoom;
    this.spread = spread;
    ((this as any).spreadBtn as HTMLElement).classList.toggle('on', spread);
    this.apply();
  }

  private scale(): number {
    if (this.zoom > 0) return this.zoom;
    const w = this.scroller.clientWidth;
    const avail = w - (w < 600 ? 24 : 48);
    const need = this.spread ? this.pageWpx * 2 + 4 : this.pageWpx;
    return Math.max(0.2, Math.min(1.6, avail / need));
  }

  private step(dir: number): void {
    const stops = [0.35, 0.5, 0.65, 0.8, 1, 1.25, 1.5, 2];
    const cur = this.scale();
    const next = dir > 0 ? stops.find((s) => s > cur + 0.01) : [...stops].reverse().find((s) => s < cur - 0.01);
    if (next) this.setZoom(next);
  }

  setZoom(z: number): void {
    this.zoom = z;
    this.apply();
    this.opts.onZoom(this.zoom, this.spread);
  }

  apply(): void {
    const s = this.scale();
    // keep the same page in view across zoom changes
    const anchor = this.visiblePage();
    this.view.style.setProperty('--pv-scale', s.toFixed(4));
    this.view.classList.toggle('spread', this.spread);
    this.zoomLabel.textContent = this.zoom === 0 ? 'Fit' : `${Math.round(s * 100)}%`;
    if (anchor) this.scrollToFrame(anchor.frame, 'start', false);
  }

  visiblePage(): PageRef | null {
    if (!this.book) return null;
    const refs = this.book.pageRefs;
    if (!refs.length) return null;
    const top = this.scroller.getBoundingClientRect().top + 40;
    // Pages are in vertical order: binary search for the first whose bottom is below the top edge.
    let lo = 0;
    let hi = refs.length - 1;
    while (lo < hi) {
      const mid = (lo + hi) >> 1;
      if (refs[mid].frame.getBoundingClientRect().bottom > top) hi = mid;
      else lo = mid + 1;
    }
    return refs[lo];
  }

  updateStatus(): void {
    if (!this.book) return;
    const total = this.book.pageRefs.length;
    const v = this.visiblePage();
    const info = this.book.info();
    const busy = info.busy && info.done < info.total ? ` · typesetting ${info.done}/${info.total}` : '';
    this.status.textContent = total ? `Page ${v ? v.n + 1 : 1} of ${total}${v ? ` (${v.folio})` : ''}${busy}` : info.busy ? 'Typesetting…' : '';
  }

  scrollToFrame(frame: HTMLElement, block: 'start' | 'nearest' = 'nearest', respectUser = true): void {
    if (!this.visible) return; // a phone showing the editor: the pages catch up when shown
    if (respectUser && performance.now() - this.lastUserScroll < 2500) return;
    const sr = this.scroller.getBoundingClientRect();
    const fr = frame.getBoundingClientRect();
    let target = this.scroller.scrollTop;
    if (block === 'start') target += fr.top - sr.top - 16;
    else if (fr.top < sr.top + 8) target += fr.top - sr.top - 16;
    else if (fr.bottom > sr.bottom - 8) target += Math.min(fr.top - sr.top - 16, fr.bottom - sr.bottom + 16);
    else return;
    this.programmatic = true;
    this.scroller.scrollTop = target;
    requestAnimationFrame(() => { this.programmatic = false; });
  }

  /** Brings the page holding a source line into view. */
  follow(sectionId: string, line: number): void {
    const ref = this.book?.pageForLine(sectionId, line);
    if (ref) this.scrollToFrame(ref.frame);
  }

  /** Scrolls straight to the page holding a source line. */
  reveal(sectionId: string, line: number): void {
    const ref = this.book?.pageForLine(sectionId, line) || this.book?.pageRefs.find((r) => r.sectionId === sectionId && !r.blank);
    if (ref) this.scrollToFrame(ref.frame, 'start', false);
  }

  /** Whether the preview is on screen (on a phone it shares the screen with the editor). */
  get visible(): boolean { return this.scroller.clientHeight > 0; }

  showSection(sectionId: string): void {
    const ref = this.book?.pageRefs.find((r) => r.sectionId === sectionId && !r.blank);
    if (ref) this.scrollToFrame(ref.frame, 'start', false);
  }

  private selectionHere(): Range | null {
    const sel = document.getSelection();
    if (!sel || sel.isCollapsed || !sel.rangeCount) return null;
    const r = sel.getRangeAt(0);
    return this.view.contains(r.commonAncestorContainer) ? r : null;
  }

  /** Copying from the pages copies the Markdown the selection was set from. */
  private copySource(e: ClipboardEvent): void {
    const r = this.selectionHere();
    if (!r || !this.book || !e.clipboardData) return;
    const src = selectionToSource(this.book, this.opts.source, this.opts.order(), r);
    if (!src) return;
    e.clipboardData.setData('text/plain', src);
    e.preventDefault();
  }

  /** The section and (fractional) source line at the top of the view. */
  topLine(): { sectionId: string; line: number } | null {
    if (!this.book || !this.visible) return null;
    const y = this.scroller.getBoundingClientRect().top + 8;
    const ref = this.visiblePage();
    if (!ref) return null;
    if (ref.blank) return { sectionId: ref.sectionId, line: 0 };
    return { sectionId: ref.sectionId, line: lineAtY(this.book, ref.sectionId, y) };
  }

  /** Scrolls so a (fractional) source line of a section is at the top of the view. */
  scrollToLine(sectionId: string, lineF: number): void {
    if (!this.book || !this.visible) return;
    const y = yForLine(this.book, sectionId, lineF);
    const sr = this.scroller.getBoundingClientRect();
    let target: number;
    if (y === null) {
      const ref = this.book.pageRefs.find((r) => r.sectionId === sectionId && !r.blank);
      if (!ref) return;
      target = this.scroller.scrollTop + ref.frame.getBoundingClientRect().top - sr.top - 16;
    } else target = this.scroller.scrollTop + y - sr.top - 8;
    target = Math.max(0, Math.round(target));
    if (Math.abs(target - this.scroller.scrollTop) < 2) return;
    this.programmatic = true;
    this.scroller.scrollTop = target;
    requestAnimationFrame(() => { this.programmatic = false; });
  }

  /** Scrolls to where a passage of source is set and lights it up briefly. */
  revealSource(sectionId: string, a: number, b: number): boolean {
    const src = this.opts.source(sectionId);
    if (!this.book || src === undefined || !this.visible) return false;
    const { range, blocks } = locateSource(this.book, sectionId, src, a, b);
    const rects = (range ? Array.from(range.getClientRects()) : blocks.flatMap((el) => [el.getBoundingClientRect()])).filter((r) => r.width > 0 && r.height > 0);
    if (!rects.length) { this.reveal(sectionId, src.slice(0, a).split('\n').length - 1); return false; }
    const sr = this.scroller.getBoundingClientRect();
    const top = Math.min(...rects.map((r) => r.top));
    this.programmatic = true;
    this.scroller.scrollTop = Math.max(0, this.scroller.scrollTop + top - sr.top - sr.height / 3);
    this.lastUserScroll = 0;
    requestAnimationFrame(() => { this.programmatic = false; });
    const base = this.flashLayer.getBoundingClientRect();
    const pad = range ? 1.5 : 4;
    this.flashLayer.replaceChildren(...(range ? Array.from(range.getClientRects()) : blocks.map((el) => el.getBoundingClientRect())).filter((r) => r.width > 0).map((r) => {
      const d = h('div', { class: 'sw-flash' });
      Object.assign(d.style, { left: `${r.left - base.left - pad}px`, top: `${r.top - base.top - pad / 2}px`, width: `${r.width + pad * 2}px`, height: `${r.height + pad}px` });
      d.addEventListener('animationend', () => d.remove());
      return d;
    }));
    return true;
  }

  private onClick(e: MouseEvent): void {
    if (this.selectionHere()) return; // selecting text to copy, not jumping to it
    const target = e.target as HTMLElement;
    const page = target.closest('.page') as HTMLElement | null;
    if (!page?.dataset.section) return;
    const lineEl = target.closest('[data-line]') as HTMLElement | null;
    const line = lineEl ? Number(lineEl.dataset.line) : Number(page.querySelector<HTMLElement>('[data-line]')?.dataset.line || 0);
    let offset: number | null = null;
    const d = document as any;
    const at = d.caretPositionFromPoint?.(e.clientX, e.clientY) ?? d.caretRangeFromPoint?.(e.clientX, e.clientY);
    const node: Node | undefined = at && (at.offsetNode ?? at.startContainer);
    if (lineEl && this.book && node && lineEl.contains(node)) {
      const p = pointToSource(this.book, this.opts.source, node, at.offset ?? at.startOffset, 'start');
      if (p && p.sectionId === page.dataset.section) offset = p.offset;
    }
    this.opts.onJump(page.dataset.section, line, offset);
  }
}
