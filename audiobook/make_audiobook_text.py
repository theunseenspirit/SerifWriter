#!/usr/bin/env python3
"""Turn the manuscript into text a text-to-speech voice can read.

This script never rewrites the book's content. It only changes how the
notation is spoken:
  - headings become "Part 3. Christianity.", "Chapter 7. ...", "Section 7 point 9. ..."
  - labels become "Premise 2.", "Conclusion 1.", "Final conclusion."
  - support lines (P2.1, P2.1.3 ...) are read without their labels, after a pause
  - the citations in parentheses at the end of a line are left out (or read, with --citations)
  - verse references, number ranges and math signs are written out as words
  - the notation guide at the top is replaced by a short spoken note

The same input always gives the same output.

Usage:
  python3 make_audiobook_text.py all-books-combined-with-parts.txt
  python3 make_audiobook_text.py BOOK.txt --out audiobook --citations sources --labels full

Options:
  --out DIR          folder for the output (default: audiobook)
  --citations MODE   none    leave out every citation (default)
                     sources read outside sources such as verses and studies,
                             leave out references to other sections
                     all     read every citation
  --labels MODE      minimal speak labels only for premises and conclusions
                             of the section itself (default)
                     full    speak every label, including support lines
  --say              on a Mac, also make one audio file per Part with the
                     built-in "say" command
  --voice NAME       voice for --say (for example Samantha or Daniel)
"""
import argparse
import os
import re
import shutil
import subprocess
import sys

ROMAN = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8,
         'IX': 9, 'X': 10, 'XI': 11, 'XII': 12, 'XIII': 13, 'XIV': 14, 'XV': 15,
         'XVI': 16, 'XVII': 17, 'XVIII': 18, 'XIX': 19, 'XX': 20}

LABEL = re.compile(r'^( *)((?:[PCADR]\d+|C)(?:\.\d+)*): (.*)$')
TRAILING_CITE = re.compile(r'\s*\(([^()]*)\)\s*$')
SECTION_REF = re.compile(r'^(any one of |all of )?(\d+\.\d+|[PCADR]\d)')

AUDIO_NOTE = [
    "In this audio edition, each premise is read with its number, and the support for it follows without a number.",
    "The citations printed in the book are left out.",
]

KIND = {'P': 'Premise', 'C': 'Conclusion', 'A': 'Axiom', 'R': 'Rule', 'D': 'Definition'}


def say_verses(text):
    """Write chapter:verse references as words a voice reads correctly."""
    # 15:38–16:4  ->  15, verse 38, to 16, verse 4
    text = re.sub(r'(\d+):(\d+)[–-](\d+):(\d+)',
                  r'\1, verse \2, to \3, verse \4', text)
    # 5:11–12  ->  5, verses 11 to 12
    text = re.sub(r'(\d+):(\d+)[–-](\d+)', r'\1, verses \2 to \3', text)
    # 15:29  ->  15, verse 29
    text = re.sub(r'(\d+):(\d+)', r'\1, verse \2', text)
    return text


def normalize(text):
    """Spoken forms for signs and abbreviations. Content is not changed."""
    text = say_verses(text)
    text = re.sub(r'(\d)\s*[–-]\s*(\d)', r'\1 to \2', text)   # number ranges
    text = re.sub(r'(\d) \+ (?=\d)', r'\1 plus ', text)
    text = re.sub(r'(\d) [−-] (?=\d)', r'\1 minus ', text)
    text = re.sub(r'(\d) × (?=\d)', r'\1 times ', text)
    text = re.sub(r' = (?=\d)', ' equals ', text)
    text = text.replace('–', ' to ')
    text = text.replace('i.e.', 'that is')
    text = text.replace('Æ', 'Ae')
    text = re.sub(r'\.\.\.', ',', text)                          # ellipsis -> short pause
    text = re.sub(r' ,', ',', text)
    text = re.sub(r',\s*,', ',', text)
    text = re.sub(r'  +', ' ', text)
    return text.strip()


def spoken_citation(cite, mode):
    """Return the citation as spoken text, or '' if it is left out."""
    if mode == 'none':
        return ''
    groups = [g.strip() for g in cite.split(';')]
    if mode == 'sources':
        groups = [g for g in groups if not SECTION_REF.match(g)]
    if not groups:
        return ''
    return 'Source: ' + '; '.join(groups) + '.'


def spoken_label(label):
    kind = KIND[label[0]]
    if label == 'C':
        return 'Final conclusion.'
    number = label[1:]
    if '.' not in number:
        return '%s %s.' % (kind, number)
    head, rest = number.split('.', 1)
    return '%s %s point %s.' % (kind, head, rest.replace('.', ' point '))


def chapter_number(lines, start):
    """A chapter's number is the number of its first section."""
    for line in lines[start + 1:]:
        m = re.match(r'### (\d+)\.\d+ ', line)
        if m:
            return m.group(1)
        if line.startswith('## ') or line.startswith('# '):
            return None
    return None


def convert(lines, citations, labels):
    out = []          # list of (part_title or None, paragraph)
    part = 'Front matter'
    # read the introduction, but not its sentence on the printed notation
    first = next(i for i, l in enumerate(lines) if l.startswith('#'))
    for line in lines[:first]:
        if line.strip() and 'P1, P2' not in line:
            out.append((part, normalize(line if line.rstrip().endswith('.') else line.rstrip() + '.')))
    for line in AUDIO_NOTE:
        out.append((part, line))
    for i in range(first, len(lines)):
        line = lines[i].rstrip()
        if not line.strip():
            continue
        m = re.match(r'# Part ([IVXL]+): (.*)$', line)
        if m:
            part = 'Part %d. %s' % (ROMAN[m.group(1)], m.group(2))
            out.append((part, '\n' + part + '.'))
            continue
        if line.startswith('## '):
            title = line[3:].strip()
            n = chapter_number(lines, i)
            text = ('Chapter %s. %s.' % (n, title)) if n else (title + '.')
            out.append((part, '\n' + normalize(text)))
            continue
        m = re.match(r'### (\d+)\.(\d+) (.*)$', line)
        if m:
            text = 'Section %s point %s. %s.' % (m.group(1), m.group(2), m.group(3))
            out.append((part, '\n' + normalize(text)))
            continue
        m = LABEL.match(line)
        if m:
            label, body = m.group(2), m.group(3)
            cite = ''
            c = TRAILING_CITE.search(body)
            if c:
                cite = spoken_citation(c.group(1), citations)
                body = body[:c.start()]
            depth = label.count('.')
            if depth == 0 or labels == 'full':
                text = spoken_label(label) + ' ' + body
            else:
                text = body
            if cite:
                text = text.rstrip() + ' ' + cite
            out.append((part, normalize(text)))
            continue
        # any other line (such as a note on translations) is read as it is,
        # with a trailing citation handled as for premises
        c = TRAILING_CITE.search(line)
        if c:
            cite = spoken_citation(c.group(1), citations)
            line = line[:c.start()].rstrip() + ((' ' + cite) if cite else '')
        out.append((part, normalize(line)))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('book')
    ap.add_argument('--out', default='audiobook')
    ap.add_argument('--citations', choices=['none', 'sources', 'all'], default='none')
    ap.add_argument('--labels', choices=['minimal', 'full'], default='minimal')
    ap.add_argument('--say', action='store_true')
    ap.add_argument('--voice', default=None)
    a = ap.parse_args()

    with open(a.book, encoding='utf-8') as f:
        lines = f.read().split('\n')
    paragraphs = convert(lines, a.citations, a.labels)

    os.makedirs(a.out, exist_ok=True)
    parts = []
    for part, text in paragraphs:
        if not parts or parts[-1][0] != part:
            parts.append((part, []))
        parts[-1][1].append(text)

    written = []
    full = []
    for n, (part, texts) in enumerate(parts):
        body = '\n\n'.join(t.strip('\n') for t in texts) + '\n'
        name = '%02d %s.txt' % (n, re.sub(r'[^A-Za-z0-9 -]', '', part).strip())
        path = os.path.join(a.out, name)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(body)
        written.append(path)
        full.append(body)
    with open(os.path.join(a.out, 'full book.txt'), 'w', encoding='utf-8') as f:
        f.write('\n\n'.join(full))

    print('Wrote %d files to %s/' % (len(written) + 1, a.out))

    if a.say:
        if not shutil.which('say'):
            sys.exit('The "say" command was not found. --say works only on a Mac.')
        for path in written:
            audio = path[:-4] + '.m4a'
            cmd = ['say', '-f', path, '-o', audio, '--data-format=aac']
            if a.voice:
                cmd[1:1] = ['-v', a.voice]
            print('Recording', os.path.basename(audio))
            subprocess.run(cmd, check=True)


if __name__ == '__main__':
    main()
