"""Convert the manuscript into plain text for reading aloud.

Usage: python3 tools/to_audiobook.py Christianity.md audiobook.txt

- Headings become spoken titles ("Part One.", "Section 7.6.").
- Premise labels become words: P1 -> "Premise 1.", P2.3 -> "Support.",
  C1 -> "So,", C -> "Conclusion.".
- Parenthetical references (sections, premises, sources, verses) are dropped;
  quotations stay.
- Line-ending backslashes are removed.
"""
import re, sys

ROMAN = {'I': 'One', 'II': 'Two', 'III': 'Three', 'IV': 'Four', 'V': 'Five',
         'VI': 'Six', 'VII': 'Seven', 'VIII': 'Eight', 'IX': 'Nine', 'X': 'Ten'}

REF = re.compile(r'\s*\((?:any one of |each of )?[^()"“”]*?(?:\d|P\d|C\d?|[A-Z][a-z]+ \d{4})[^()"“”]*\)')


def speak(line):
    line = line.rstrip().rstrip('\\').rstrip()
    if not line.strip():
        return ''
    m = re.match(r'^# (?:Part ([IVX]+): )?(.*)$', line)
    if m:
        return (f'Part {ROMAN.get(m.group(1), m.group(1))}. {m.group(2)}.' if m.group(1)
                else f'{m.group(2)}.')
    m = re.match(r'^## (.*)$', line)
    if m:
        return f'Chapter: {m.group(1)}.'
    m = re.match(r'^#{3,4} ([\d.]+) (.*)$', line)
    if m:
        return f'Section {m.group(1)}. {m.group(2)}.'
    m = re.match(r'^\s*(P\d+(?:\.\d+)*|C\d*): (.*)$', line)
    if m:
        lab, text = m.groups()
        text = REF.sub('', text).strip()
        text = re.sub(r'^Therefore, ', '', text) if lab == 'C' else text
        if lab == 'C':
            prefix = 'Conclusion.'
        elif lab.startswith('C'):
            prefix = ''
        elif '.' in lab:
            prefix = 'Support.'
        else:
            prefix = f'Premise {lab[1:]}.'
        text = text[0].upper() + text[1:] if text else text
        return f'{prefix} {text}'.strip()
    return REF.sub('', line).strip()


def main(src, out):
    lines = open(src, encoding='utf-8').read().split('\n')
    spoken = []
    for l in lines:
        s = speak(l)
        if s:
            if l.startswith('#'):
                spoken.append('')
            spoken.append(s)
    open(out, 'w', encoding='utf-8').write('\n'.join(spoken).strip() + '\n')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
