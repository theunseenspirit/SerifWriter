# Tools

Python 3 scripts used to edit and check the manuscript.

## Checks

Run both from the `handbook` folder:

    python3 tools/validate_all.py Christianity.md later-volumes.md
    python3 tools/audit.py Christianity.md later-volumes.md

- `validate_all.py` checks the form of each syllogism: premise labels,
  indentation, line-ending backslashes, that every cited label and section
  exists, that ranges of sections run forward, that each heading matches its
  conclusion word for word, that every premise is used by the conclusion or by
  another section, and that a premise that cites some of its supporting lines
  cites all of them. It ignores the numbers of ancient sources, such as
  "Antiquities 20.200."
- `audit.py` checks the book as one argument: which sections no chain of
  citations leads to from the final conclusions (33.1, 33.2, 33.3, 34.15),
  whether any section rests on itself through a chain of citations, which
  premises only restate their one supporting line, and which lines restate a
  cited conclusion in other words.
- `verify_improvements.py` checks each of the hundred items of `IMPROVEMENTS.md`
  and writes the evidence to `VERIFICATION.md`, testing the checks by planting
  faults; see its first lines for how to run it.
- `to_audiobook.py` turns the manuscript into plain text for reading aloud:
  `python3 tools/to_audiobook.py Christianity.md audiobook.txt`.

## Scripts used for edits

- `improve100_part1.py` to `improve100_part5.py` and `improve100_fix_later.py`
  made the hundred improvements listed in `IMPROVEMENTS.md`, using `edlib.py`.
- `restructure.py` split the old 7.6 into the two-premise 7.6 and 7.7 with its
  sub-arguments, and renumbered the later sections of chapter 7.
- `volume_split.py` moved Parts IV–XIV to `later-volumes.md`, rewrote the
  Introduction, and gave 7.8 the two-premise layout with sub-arguments in 7.9.
- `external_batch1.py` added the first batch of new external-error items.
- `dump.py`, `dump2.py`, `assemble.py`, `assemble2.py`, `append.py`, and
  `reorder.py` were used to add, renumber, and reorder the contradiction pairs
  in 7.6. They were written for one-time use and refer to working paths.
