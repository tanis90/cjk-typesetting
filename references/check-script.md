# Check script

`scripts/check_typography.py` finds candidates for rules 1 to 8 in a file or on stdin. It does not fix anything. Rules 9 and 10 (proper-noun capitalization, abbreviations) and rules 11 and 12 (style choices) need judgment and are not covered.

Output is a list of candidates, not errors. Several correct constructions match a pattern. Confirm each hit against [exceptions.md](exceptions.md) before changing it.

---

## Usage

```bash
# One or more files
python scripts/check_typography.py README.md docs/guide.md

# Stdin
cat draft.md | python scripts/check_typography.py -

# Machine-readable
python scripts/check_typography.py draft.md --json

# For a pre-commit hook or CI: exit 1 when anything is found
python scripts/check_typography.py draft.md --fail-on-issue

# Also check inside code spans and fenced blocks (off by default)
python scripts/check_typography.py draft.md --no-skip-code
```

Python 3.8 or later. No dependencies. Files are read as UTF-8.

Exit codes: `0` clean or issues found, `1` issues found with `--fail-on-issue`, `2` a file was missing.

---

## What is skipped by default

- Inline code spans: `` `like this` ``
- Fenced code blocks: lines between ``` or ~~~

These are never the script's business. Code, URLs, and literals are exempt from every rule. Pass `--no-skip-code` to include them.

YAML frontmatter at the top of a file is not auto-detected. If the file starts with a `---` block, strip it before checking, or expect candidates from it.

---

## Pattern table

| id | Rule | Finds | Example hit |
|---|---|---|---|
| `han-latin` | 1 | Han character, then a Latin letter | `在L` |
| `latin-han` | 1 | Latin letter, then a Han character | `d上` |
| `han-digit` | 2 | Han character, then a digit | `了5` |
| `digit-han` | 2 | Digit, then a Han character | `0元` |
| `digit-unit` | 3 | Digit, then a Latin letter (unit) | `0G` |
| `space-before-fw` | 4 | Space before full-width punctuation | ` ，` |
| `space-after-fw` | 4 | Space after full-width opening punctuation | `（ ` |
| `hw-comma` | 5 | Half-width comma between Han characters | `能,您` |
| `hw-period` | 5 | Half-width period between Han characters | `好.吗` |
| `hw-bang` | 5 | Half-width `!` or `?` right after a Han character | `嗨!` |
| `stacked` | 7 | Two or more full-width `！` or `？` in a row | `？！？！` |
| `fw-digit` | 8 | Full-width digit | `１` |

The Han range is the CJK Unified Ideographs block (U+4E00 to U+9FFF) plus Extension A. Hiragana, katakana, and Hangul are not included.

---

## Output format

Text mode, one line per candidate:

```
draft.md:L3    rule 1  han-latin       我们的S
draft.md:L3    rule 5  hw-comma        能,您
draft.md:L5    rule 7  stacked         ！！！
draft.md:L8    rule 8  fw-digit        ０ x3

14 candidate(s). Rule counts: {1: 6, 5: 4, 7: 2, 8: 2}
Candidates, not errors. Confirm each against references/exceptions.md.
```

`x3` means the same matched text occurs three times on that line.

JSON mode returns an array:

```json
[
  {
    "line": 3,
    "rule": 1,
    "id": "han-latin",
    "desc": "Han followed by Latin letter with no space",
    "match": "我们的S",
    "count": 1,
    "file": "draft.md"
  }
]
```

`file` is absent for stdin input.

---

## Known false positives

The script reports these. They are correct. Leave them.

| Hit | Why it's correct |
|---|---|
| `瓣F` in `豆瓣FM` | Official product spelling (exceptions) |
| `h,` in `「Stay hungry, stay foolish.」` | English quote keeps half-width punctuation (rule 6) |
| `0°`, `5%` | Degree and percent signs bind to the number |
| Any hit inside a URL or path | Never touch literals |

A quick rule of thumb: if the two characters on either side of the hit are both inside a Latin run, the hit is probably an English phrase, not a Chinese sentence.

---

## Known gaps

- Half-width stacked punctuation (`!!!`) is reported as `hw-bang` under rule 5, not under rule 7. Converting to full-width fixes both.
- Half-width parentheses around Latin text in a Chinese sentence (`成像 (NMRI) 是`) are not caught. Rule 5 covers them; check by eye.
- Half-width semicolons and colons between Han characters are not in the patterns. Rare enough that the read-through catches them.
- Quotation marks are not checked at all. Quote style is a project choice; see [style-choices.md](style-choices.md).
- The script does not detect sentences. A Latin word that happens to sit next to a Han character across a sentence boundary (rare) will be reported.
