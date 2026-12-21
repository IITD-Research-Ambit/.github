#!/usr/bin/env python3
"""Build a LaTeX reference index from catalog.json.

The catalog stores titles, albums, and official URLs only.
Puzzle statements, hints, answers, and solutions stay on brainstellar.com.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATALOG = json.loads((ROOT / "catalog.json").read_text())
ORDER = CATALOG["order"]
PUZZLES = CATALOG["puzzles"]

DIFFICULTIES = ["Easy", "Medium", "Hard", "Deadly"]
TOPICS = ["Probability", "Discrete Maths", "Strategy", "General Tricks"]


def tex_escape(text: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(ch, ch) for ch in text)


def puzzle_link(puzzle: dict) -> str:
    return rf"\href{{{puzzle['url']}}}{{{tex_escape(puzzle['title'])}}}"


def topics_text(puzzle: dict) -> str:
    return ", ".join(tex_escape(topic) for topic in puzzle["topics"])


def table_rows(ids: list[str]) -> str:
    lines = []
    for n, pid in enumerate(ids, start=1):
        puzzle = PUZZLES[pid]
        lines.append(
            " & ".join(
                [
                    str(n),
                    puzzle["id"],
                    puzzle_link(puzzle),
                    tex_escape(puzzle["difficulty"]),
                    topics_text(puzzle),
                ]
            )
            + r" \\"
        )
    return "\n".join(lines)


def section_table(ids: list[str]) -> str:
    header = r"""
\begin{longtable}{@{}r r p{0.42\textwidth} l p{0.22\textwidth}@{}}
\toprule
\# & ID & Puzzle & Level & Topic \\
\midrule
\endhead
\bottomrule
\endfoot
"""
    return header + table_rows(ids) + "\n\\end{longtable}\n"


def ids_where(predicate) -> list[str]:
    return [pid for pid in ORDER if predicate(PUZZLES[pid])]


def build() -> str:
    counts = {level: len(ids_where(lambda p, level=level: p["difficulty"] == level)) for level in DIFFICULTIES}
    topic_counts = {topic: len(ids_where(lambda p, topic=topic: topic in p["topics"])) for topic in TOPICS}

    parts = [
        r"""\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{array}
\usepackage{hyperref}
\usepackage{xcolor}
\usepackage{fancyhdr}
\usepackage{enumitem}

\hypersetup{
  colorlinks=true,
  linkcolor=blue!50!black,
  urlcolor=blue!60!black,
  pdftitle={Brainstellar Puzzle Index},
  pdfauthor={Reference catalog}
}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{Brainstellar Puzzle Index}
\fancyhead[R]{\thepage}
\fancyfoot[C]{\footnotesize Source: Brainstellar, \url{https://brainstellar.com/}}
\renewcommand{\headrulewidth}{0.4pt}

\title{Brainstellar Puzzle Index}
\author{Reference catalog of titles, albums, and official pages\\
Credit: Brainstellar (\url{https://brainstellar.com/}), by Varun Seth}
\date{Collected 21 December 2026}

\begin{document}
\maketitle

\begin{abstract}
This document is a reference index of the 101 puzzles listed on
\href{https://brainstellar.com/}{brainstellar.com}.
Credit: all puzzles, puzzle titles, numbering, and album organisation are from
Brainstellar, created and maintained by Varun Seth (\url{https://brainstellar.com/}).
Each entry gives the site's puzzle ID, title, difficulty album, topic album,
and a link to the official page, where the statement, hint, answer, and solution are published.
The puzzle text and solutions are copyrighted by Brainstellar and are not reproduced here.
\end{abstract}

\tableofcontents
\newpage

\section{How to use this index}

Brainstellar groups puzzles in two ways.
Difficulty albums are Easy, Medium, Hard, and Deadly.
Topic albums are Probability, Discrete Maths, Strategy, and General Tricks.
A puzzle belongs to one difficulty album and one topic album.

Open the linked page for the full puzzle and its stepwise solution.
The official collection is at \url{https://brainstellar.com/puzzles/}.

\begin{itemize}[leftmargin=1.5em]
""",
        rf"  \item Total puzzles: {len(ORDER)}",
    ]
    for level in DIFFICULTIES:
        parts.append(rf"  \item {level}: {counts[level]}")
    for topic in TOPICS:
        parts.append(rf"  \item {topic}: {topic_counts[topic]}")
    parts.append(
        r"""\end{itemize}

\section{Complete list}
"""
    )
    parts.append(section_table(ORDER))

    parts.append(r"\section{By difficulty}" + "\n")
    for level in DIFFICULTIES:
        ids = ids_where(lambda p, level=level: p["difficulty"] == level)
        parts.append(rf"\subsection{{{level} ({len(ids)})}}" + "\n")
        parts.append(section_table(ids))

    parts.append(r"\section{By topic}" + "\n")
    for topic in TOPICS:
        ids = ids_where(lambda p, topic=topic: topic in p["topics"])
        parts.append(rf"\subsection{{{tex_escape(topic)} ({len(ids)})}}" + "\n")
        parts.append(section_table(ids))

    alpha = sorted(ORDER, key=lambda pid: PUZZLES[pid]["title"].lower())
    parts.append(r"\section{Alphabetical list}" + "\n")
    parts.append(section_table(alpha))

    parts.append(
        r"""
\section{Source and rights}

Credit: Brainstellar (\url{https://brainstellar.com/}), created and maintained by Varun Seth.
Puzzle titles, numbering, and album placement were read from the public album pages on
\url{https://brainstellar.com/} on 21 December 2026.
The site states \copyright{} BRAINSTELLAR.
This index is an unofficial reference catalog; it is not published by Brainstellar.
Read each puzzle and its solution on the official page linked from this index.

\end{document}
"""
    )
    return "\n".join(parts)


def main() -> None:
    out = ROOT / "brainstellar-index.tex"
    out.write_text(build())
    print(f"wrote {out} ({len(ORDER)} puzzles)")


if __name__ == "__main__":
    main()
