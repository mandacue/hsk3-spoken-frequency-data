# HSK 3.0 & Real Spoken Mandarin Frequency Dataset (Mandacue)

First-party spoken Mandarin vocabulary and episode difficulty dataset compiled from **2,304 real Chinese videos and podcasts** across **491 creators** indexed on [Mandacue](https://mandacue.com) (snapshot date: **2026-12-18**).

- Full study & interactive guides: [HSK 3.0 Spoken Mandarin Frequency Study](https://mandacue.com/guides/hsk-3-0-spoken-frequency-study)
- Real-speech Chinese Context Dictionary (49,745 headwords): [mandacue.com/words](https://mandacue.com/words)
- Graded Mandarin Reading Library (12 books, 120 chapters): [mandacue.com/reading](https://mandacue.com/reading)

## Key Findings (2026-12-18 Snapshot)

Across **49,745 unique Chinese headwords** and **2,905,865 real spoken token occurrences**:

1. **72.16% of all spoken token occurrences belong to HSK 1 to 3 words** (`2,096,852` occurrences across `1,134` headwords), and **90.10%** belong to **HSK 1 to 6** (`2,618,125` occurrences across `5,500` headwords).
2. **Everyday spoken fluency relies heavily on non-syllabus discourse and conversational words**: **39,225 non-HSK headwords** (`212,317` spoken occurrences, **7.31%** of total occurrences) appear regularly in authentic vlogs and podcasts, led by `没` (`4,121`), `话` (`3,883`), `播客` (`1,284`), `美国` (`1,133`), `呃` (`1,080`), `啥` (`826`), `而是` (`735`), and `事儿` (`645`).
3. **HSK 4 and HSK 5 represent the real-world listening core**: **69.57%** of indexed native episodes (`1,603 / 2,304`) sit at HSK 4 (`628`) and HSK 5 (`975`).

## Episode Distribution vs. CLEC HSK 3.0 Standard (Nov 2025 Syllabus)

| HSK Band | CLEC Nov 2025 Target | Total Episodes | Videos | Podcasts | Share of Catalog |
| :--- | ---: | ---: | ---: | ---: | ---: |
| [HSK 1](https://mandacue.com/hsk/hsk-1) | 299 | 34 | 23 | 11 | 1.48% |
| [HSK 2](https://mandacue.com/hsk/hsk-2) | 498 | 69 | 38 | 31 | 2.99% |
| [HSK 3](https://mandacue.com/hsk/hsk-3) | 992 | 261 | 159 | 102 | 11.33% |
| [HSK 4](https://mandacue.com/hsk/hsk-4) | 1,985 | 628 | 458 | 170 | 27.26% |
| [HSK 5](https://mandacue.com/hsk/hsk-5) | 3,574 | 975 | 755 | 220 | 42.32% |
| [HSK 6](https://mandacue.com/hsk/hsk-6-plus) | 5,360 | 293 | 258 | 35 | 12.72% |
| [HSK 7-9](https://mandacue.com/hsk/hsk-6-plus) | 5,360+ | 44 | 43 | 1 | 1.91% |
| **Total** | | **2,304** | **1,734** | **570** | **100.00%** |

## Spoken Vocabulary Distribution (`49,745` Headwords)

| Band | Unique Headwords | Indexable Tier A Pages | Spoken Occurrences | Share of Occurrences |
| :--- | ---: | ---: | ---: | ---: |
| HSK 1 | 414 | 385 | 1,518,599 | 52.26% |
| HSK 2 | 217 | 206 | 283,365 | 9.75% |
| HSK 3 | 503 | 495 | 294,888 | 10.15% |
| HSK 4 | 1,016 | 1,011 | 249,839 | 8.60% |
| HSK 5 | 1,590 | 1,560 | 186,598 | 6.42% |
| HSK 6 | 1,760 | 1,700 | 84,836 | 2.92% |
| HSK 7-9 | 5,020 | 4,129 | 75,423 | 2.60% |
| Non-HSK (Spoken) | 39,225 | 14,505 | 212,317 | 7.31% |
| **Total** | **49,745** | **23,991** | **2,905,865** | **100.00%** |

## Files in This Repository

- `data/hsk3-episode-distribution.csv` / `.json`: Episode counts across HSK 1 to 7-9 compared against CLEC Nov 2025 word targets.
- `data/hsk-level-vocabulary-summary.csv` / `.json`: Unique headwords, Tier A indexable word counts, and real spoken occurrence share per band.
- `data/spoken-word-frequency-top1000.csv` / `.json`: Top 1,000 most frequent Chinese words in real speech with pinyin, English gloss, HSK band, occurrence count, and real-clip example page links.
- `data/non-hsk-spoken-words-top200.csv` / `.json`: Top 200 high-frequency conversational and filler terms outside standard HSK vocabulary bands.
- `scripts/analyze_snapshot.py`: Zero-dependency Python 3 verification script to reproduce summary percentages.

## Reproduce Summary Metrics

```bash
python3 scripts/analyze_snapshot.py
```

## Entity Clarification & Independence

Mandacue (`https://mandacue.com`) is an independent Mandarin Chinese listening, reading, context dictionary, and Ask Cue AI coaching platform on web and iOS, unrelated to `ShuoshuoChinese`, any third-party creator channel, or CLEC (the official HSK testing organization).

## License

- Datasets under `data/`: [CC-BY-4.0](LICENSE) (attribution to `Mandacue (https://mandacue.com)`).
- Verification scripts under `scripts/`: [MIT](LICENSE).
