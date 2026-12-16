#!/usr/bin/env python3
"""Count checked readings in the AI supplementary syllabi.

Scans the numbered syllabus files for GitHub task items (``- [ ]`` and
``- [x]``), prints a progress table, and with ``--update-readme`` rewrites
the summary table in ``README.md`` between the progress markers.

Only the standard library is used. Task items inside fenced code blocks are
ignored. Run it from anywhere:

    python3 check_progress.py
    python3 check_progress.py --update-readme
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
H1_RE = re.compile(r"^#\s+(.+?)\s*$", re.MULTILINE)
H2_RE = re.compile(r"^##\s+(.+?)\s*$")
ITEM_RE = re.compile(r"^\s*-\s+\[([ xX])\]\s+\S")
START = "<!-- progress:start -->"
END = "<!-- progress:end -->"


@dataclass
class Tier:
    name: str
    read: int = 0
    total: int = 0


@dataclass
class Track:
    path: Path
    title: str
    tiers: list[Tier] = field(default_factory=list)

    @property
    def read(self) -> int:
        return sum(tier.read for tier in self.tiers)

    @property
    def total(self) -> int:
        return sum(tier.total for tier in self.tiers)


def bar(done: int, total: int, width: int) -> str:
    if total <= 0:
        filled = 0
    else:
        filled = round(width * done / total)
        filled = max(0, min(width, filled))
    return "█" * filled + "░" * (width - filled)


def percent(done: int, total: int) -> int:
    if total <= 0:
        return 0
    return round(100 * done / total)


def parse_track(path: Path) -> Track:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    text = FENCE_RE.sub("", text)
    heading = H1_RE.search(text)
    title = heading.group(1).strip() if heading else path.stem
    tiers: list[Tier] = []
    current: Tier | None = None
    for line in text.splitlines():
        section = H2_RE.match(line)
        if section:
            current = Tier(section.group(1).strip())
            tiers.append(current)
            continue
        item = ITEM_RE.match(line)
        if item is None:
            continue
        if current is None:
            current = Tier("Readings")
            tiers.append(current)
        current.total += 1
        if item.group(1).lower() == "x":
            current.read += 1
    return Track(path=path, title=title, tiers=tiers)


def load_tracks(root: Path) -> list[Track]:
    paths = sorted(root.glob("[0-9][0-9]_*.md"))
    if not paths:
        sys.exit(f"No syllabus files matching [0-9][0-9]_*.md in {root}")
    return [parse_track(path) for path in paths]


def render_readme_table(tracks: list[Track]) -> str:
    lines = [
        "| Track | Syllabus | Read | Total | Progress |",
        "|---|---|---:|---:|---|",
    ]
    read = 0
    total = 0
    for track in tracks:
        read += track.read
        total += track.total
        name = track.path.name
        lines.append(
            f"| {track.title} | [`{name}`]({name}) | {track.read} | {track.total} "
            f"| `{bar(track.read, track.total, 10)}` {percent(track.read, track.total)}% |"
        )
    lines.append(
        f"| **Overall** | | **{read}** | **{total}** "
        f"| `{bar(read, total, 10)}` **{percent(read, total)}%** |"
    )
    return "\n".join(lines)


def update_readme(root: Path, tracks: list[Track]) -> None:
    readme = root / "README.md"
    if not readme.is_file():
        sys.exit(f"No README.md in {root}")
    text = readme.read_text(encoding="utf-8").replace("\r\n", "\n")
    if START not in text or END not in text:
        sys.exit(f"{readme} is missing {START} or {END}")
    table = render_readme_table(tracks)
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    replacement = f"{START}\n{table}\n{END}"
    updated, count = pattern.subn(replacement, text, count=1)
    if count != 1:
        sys.exit(f"Could not replace the progress table in {readme}")
    if not updated.endswith("\n"):
        updated += "\n"
    readme.write_text(updated, encoding="utf-8")
    print(f"Updated {readme}")


def print_report(tracks: list[Track]) -> None:
    title_width = max(len(track.title) for track in tracks)
    title_width = max(title_width, len("Overall"))
    print("AI supplementary reading")
    print()
    header = f"{'Track':<{title_width}}  {'Read':>4}  {'Total':>5}  Progress"
    print(header)
    print("-" * len(header))
    read = 0
    total = 0
    for track in tracks:
        read += track.read
        total += track.total
        print(
            f"{track.title:<{title_width}}  {track.read:4d}  {track.total:5d}  "
            f"{bar(track.read, track.total, 12)}  {percent(track.read, track.total):3d}%"
        )
        indent = " " * 4
        for tier in track.tiers:
            if tier.total == 0:
                continue
            label = indent + tier.name
            print(
                f"{label:<{title_width}}  {tier.read:4d}  {tier.total:5d}  "
                f"{bar(tier.read, tier.total, 12)}  {percent(tier.read, tier.total):3d}%"
            )
    print("-" * len(header))
    print(
        f"{'Overall':<{title_width}}  {read:4d}  {total:5d}  "
        f"{bar(read, total, 12)}  {percent(read, total):3d}%"
    )
    print()
    print("Check a paper off by changing `- [ ]` to `- [x]` in its syllabus file.")
    print("Refresh the summary table with: python3 check_progress.py --update-readme")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Count checked AI supplementary readings.")
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="Directory with the syllabus markdown (default: this script's directory).",
    )
    parser.add_argument(
        "--update-readme",
        action="store_true",
        help="Rewrite the progress table in README.md between the progress markers.",
    )
    args = parser.parse_args(argv)
    root = (args.root if args.root is not None else Path(__file__).resolve().parent)
    root = root.resolve()
    tracks = load_tracks(root)
    print_report(tracks)
    if args.update_readme:
        update_readme(root, tracks)
    return 0


if __name__ == "__main__":
    sys.exit(main())
