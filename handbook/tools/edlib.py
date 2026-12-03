import re

class Doc:
    def __init__(self, path):
        self.t = open(path).read()

    def rep(self, old, new, count=1):
        n = self.t.count(old)
        if n != count:
            raise SystemExit(f"expected {count} match(es), found {n}:\n{old[:200]}")
        self.t = self.t.replace(old, new)

    def _start(self, heading_prefix):
        lines = self.t.split('\n')
        idx = [i for i, l in enumerate(lines) if l.startswith(heading_prefix)]
        if len(idx) != 1:
            raise SystemExit(f"heading {heading_prefix!r}: {len(idx)} matches")
        return lines, idx[0]

    def span(self, heading_prefix):
        """Line span of a section, up to the next heading at its level or above."""
        lines, i = self._start(heading_prefix)
        level = len(heading_prefix) - len(heading_prefix.lstrip('#'))
        j = i + 1
        while j < len(lines):
            l = lines[j]
            if l.startswith('#'):
                lv = len(l) - len(l.lstrip('#'))
                if lv <= level:
                    break
            j += 1
        return lines, i, j

    def section(self, heading_prefix):
        lines, i, j = self.span(heading_prefix)
        return '\n'.join(lines[i:j])

    def replace_section(self, heading_prefix, new_text):
        lines, i, j = self.span(heading_prefix)
        new = new_text.rstrip('\n').split('\n') + ['']
        self.t = '\n'.join(lines[:i] + new + lines[j:])

    def insert_before(self, heading_prefix, text):
        lines, i = self._start(heading_prefix)
        new = text.rstrip('\n').split('\n') + ['']
        self.t = '\n'.join(lines[:i] + new + lines[i:])

    def insert_after(self, heading_prefix, text):
        lines, i, j = self.span(heading_prefix)
        new = text.rstrip('\n').split('\n') + ['']
        self.t = '\n'.join(lines[:j] + new + lines[j:])

    def save(self, path):
        self.t = re.sub(r'\n{3,}', '\n\n', self.t)
        open(path, 'w').write(self.t)


def renumber_tokens(text, mapping):
    """Rewrite section numbers in citations and headings by mapping, simultaneously.
    Skips numbers that follow a capitalized source name (e.g. 'Antiquities 20.200')."""
    keys = sorted(mapping, key=len, reverse=True)
    pat = re.compile(r'(?<![\w.:])(' + '|'.join(re.escape(k) for k in keys) + r')(?![\d.]*\d)')
    def sub(m):
        before = text[max(0, m.start() - 40):m.start()]
        if re.search(r'[A-Z][A-Za-z]+,? $', before) and not re.search(r'(?:^|[\s(;])(?:of|and|to|in) $', before):
            return m.group(1)
        return mapping[m.group(1)]
    return pat.sub(sub, text)
