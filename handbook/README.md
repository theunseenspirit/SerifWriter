# A Handbook of Religious Argument: Christianity

- `Christianity.md` is the manuscript of this volume: the Introduction and
  Parts I–III.
- `later-volumes.md` holds Parts IV–XIV (the other religions and the closing
  part on agnosticism), set aside for later volumes. Its references to
  sections of Parts I–III use this volume's numbering.

Each section is one syllogism: P1, P2, and so on are premises, indented lines
support the premise above them, C is the conclusion, and the parentheses give
what each line rests on.

`IMPROVEMENTS.md` lists the hundred improvements of the latest revision, and
`VERIFICATION.md` gives the evidence that each was made.

`tools/` holds the scripts used to edit and check the manuscript. To check it:

    python3 tools/validate_all.py Christianity.md later-volumes.md
    python3 tools/audit.py Christianity.md later-volumes.md
