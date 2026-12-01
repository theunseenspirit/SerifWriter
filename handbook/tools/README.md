# Tools

Python 3 scripts used to edit and check `Systematic.md`.

- `validate_all.py` checks the whole manuscript: premise labels, indentation,
  line-ending backslashes, and that every reference in parentheses points to a
  premise or section that exists. Run `python3 tools/validate_all.py Systematic.md`.
- `restructure.py` split the old 7.6 into the two-premise 7.6 and 7.7 with its
  sub-arguments, and renumbered the later sections of chapter 7.
- `external_batch1.py` added the first batch of new external-error items.
- `dump.py`, `dump2.py`, `assemble.py`, `assemble2.py`, `append.py`, and
  `reorder.py` were used to add, renumber, and reorder the contradiction pairs
  in 7.6. They were written for one-time use and refer to working paths.
