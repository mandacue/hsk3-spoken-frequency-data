#!/usr/bin/env python3
"""Verify and summarize the Mandacue 2026-12-18 HSK 3.0 spoken frequency snapshot."""

import csv
import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_csv(name: str) -> list[dict[str, str]]:
    with (DATA_DIR / name).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> None:
    ep_rows = load_csv("hsk3-episode-distribution.csv")
    vocab_rows = load_csv("hsk-level-vocabulary-summary.csv")
    top1000 = load_csv("spoken-word-frequency-top1000.csv")
    non_hsk = load_csv("non-hsk-spoken-words-top200.csv")

    total_eps = sum(int(r["total_episodes"]) for r in ep_rows)
    total_occ = sum(int(r["total_occurrences"]) for r in vocab_rows)
    hsk13_occ = sum(
        int(r["total_occurrences"])
        for r in vocab_rows
        if r["level"] in {"HSK 1", "HSK 2", "HSK 3"}
    )
    hsk16_occ = sum(
        int(r["total_occurrences"])
        for r in vocab_rows
        if r["level"] in {"HSK 1", "HSK 2", "HSK 3", "HSK 4", "HSK 5", "HSK 6"}
    )

    meta = json.loads((DATA_DIR / "hsk-level-vocabulary-summary.json").read_text(encoding="utf-8"))["metadata"]

    print("Mandacue HSK 3.0 Spoken Mandarin Corpus Summary")
    print(f"- Snapshot date: {meta['snapshot_date']}")
    print(f"- Episodes: {total_eps:,} ({meta['video_episodes']:,} videos / {meta['podcast_episodes']:,} podcasts)")
    print(f"- Unique headwords: {meta['unique_headwords']:,} | Total spoken occurrences: {total_occ:,}")
    print(f"- Cumulative HSK 1-3 spoken occurrence share: {hsk13_occ / total_occ * 100:.2f}%")
    print(f"- Cumulative HSK 1-6 spoken occurrence share: {hsk16_occ / total_occ * 100:.2f}%")
    print(f"- Top-1000 words exported: {len(top1000)} | Top-200 non-HSK spoken words exported: {len(non_hsk)}")


if __name__ == "__main__":
    main()
