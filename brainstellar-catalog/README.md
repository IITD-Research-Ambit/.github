# Brainstellar puzzle index

> **Credit:** All puzzles, titles, numbering, and album organisation are from [Brainstellar](https://brainstellar.com/), created and maintained by Varun Seth. This is an unofficial reference catalog, not published by Brainstellar.

A LaTeX reference catalog of the puzzles listed on [brainstellar.com](https://brainstellar.com/).

The site currently lists **101** puzzles. Each entry records:

- the official puzzle ID and title
- the difficulty album (Easy, Medium, Hard, or Deadly)
- the topic album (Probability, Discrete Maths, Strategy, or General Tricks)
- a link to the official page, which publishes the statement, hint, answer, and solution

Puzzle statements, hints, answers, and solutions are copyrighted by Brainstellar (`© BRAINSTELLAR`) and are not copied into this catalog. The site's `robots.txt` also marks AI use of the content as `use=reference`.

## Files

- `brainstellar-index.tex` — the LaTeX document
- `brainstellar-index.pdf` — compiled PDF, if TeX Live was available when the catalog was built
- `catalog.json` — titles, albums, and URLs used to generate the document
- `build_index.py` — regenerates the `.tex` file from `catalog.json`

## Build

```bash
python3 build_index.py
pdflatex brainstellar-index.tex
pdflatex brainstellar-index.tex
```

Run `pdflatex` twice so the table of contents is filled in.
