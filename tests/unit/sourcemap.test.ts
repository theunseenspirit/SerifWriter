import { test } from 'node:test';
import assert from 'node:assert/strict';
import { normSource, sourceOffset, nearest, lineStart, lineOf } from '../../src/md/sourcemap.ts';

test('only printing letters and digits count, lower-cased', () => {
  const src = '- **Bold** “quote”, a [link](https://x.org/abc) and a note[^1]{^Plato}.';
  assert.equal(normSource(src).text, 'boldquotealinkandanote');
});

test('list markers, quote marks, headings and task boxes print nothing; labels do', () => {
  assert.equal(normSource('12. Item').text, 'item');
  assert.equal(normSource('> > ## Heading').text, 'heading');
  assert.equal(normSource('- [x] Done').text, 'done');
  assert.equal(normSource('\tP6.1: Text').text, 'p61text');
  // A line start only counts as one at a real line start.
  assert.equal(normSource('a 1. b', 2).text, '1b');
});

test('each character keeps its source offset', () => {
  const src = 'A *b* c';
  const n = normSource(src);
  assert.deepEqual(n.pos.map((p) => src[p]), ['A', 'b', 'c']);
});

test('a selection on the page maps back to the source, emphasis marks included', () => {
  const src = 'After the argument, "quoted words" and **bold Zeno** appear.';
  // "bold Zeno" on the page: letters 25..33 of the block
  const n = normSource(src).text.indexOf('boldzeno');
  const a = sourceOffset(src, 0, n, 'start');
  const b = sourceOffset(src, 0, n + 8, 'end');
  assert.equal(src.slice(a, b), '**bold Zeno**');
  // punctuation is taken only when the selection took some
  const q = normSource(src).text.indexOf('quoted');
  assert.equal(src.slice(sourceOffset(src, 0, q, 'start'), sourceOffset(src, 0, q + 11, 'end')), 'quoted words');
  assert.equal(src.slice(sourceOffset(src, 0, q, 'start', { punct: true }), sourceOffset(src, 0, q + 11, 'end', { punct: true })), '"quoted words"');
});

test('a whole block takes its line start and end', () => {
  const src = 'x\n\tP6.1: The step.\nnext';
  const s = lineStart(src, 1);
  assert.equal(src.slice(sourceOffset(src, s, 0, 'start'), sourceOffset(src, s, 10, 'end', { whole: true })), '\tP6.1: The step.');
  assert.equal(lineOf(src, s + 3), 1);
});

test('the nearest occurrence wins', () => {
  assert.equal(nearest('abcxabcxabc', 'abc', 5), 4);
  assert.equal(nearest('abcxabcxabc', 'abc', 9), 8);
  assert.equal(nearest('abc', 'zz', 0), -1);
});
