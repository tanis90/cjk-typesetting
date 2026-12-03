# 中文文案排版（cjk-typesetting）

An agent skill that checks and fixes the typography of Chinese and mixed Chinese-English text: spacing between Chinese and Latin letters or numbers, full-width versus half-width punctuation and digits, stacked punctuation, and proper-noun capitalization.

Rules follow [中文文案排版指北](https://github.com/sparanoid/chinese-copywriting-guidelines) by sparanoid (MIT). It fixes the characters between the words and leaves the words alone.

```
我们的SaaS平台帮助企业提升效率。使用AI-Powered分析,已有5000+企业选择!!!
                            ↓
我们的 SaaS 平台帮助企业提升效率。使用 AI-Powered 分析，已有 5000+ 企业选择！
```

## What it does

| Fixes directly | Flags for you |
|---|---|
| Space between Chinese and Latin (`在LeanCloud上` → `在 LeanCloud 上`) | Unknown official spelling of a product name |
| Space between Chinese and numbers (`5000元` → `5000 元`) | Mixed quote styles with no style guide |
| Number and unit (`10Gbps` → `10 Gbps`) | Anything inside code, URLs, or literals |
| Full-width punctuation in Chinese sentences (`分析,您` → `分析，您`) | |
| Half-width inside English phrases (kept as is) | |
| Stacked punctuation (`!!!` → `！`) | |
| Full-width digits (`１０００` → `1000`) | |
| Proper-noun capitalization (`github` → `GitHub`) | |

It does not rewrite wording, fix grammar, or translate. For that, use a copy-editing or copywriting skill.

## Install

Requires an agent that supports the [Agent Skills spec](https://agentskills.io): Claude Code, Codex, Cursor, or any harness that reads a `SKILL.md`.

```bash
# With the skills CLI
npx skills add tanis90/cjk-typesetting

# Or copy the folder into your skills directory
git clone https://github.com/tanis90/cjk-typesetting.git
cp -r cjk-typesetting ~/.agents/skills/cjk-typesetting
```

No dependencies for the skill itself. The optional check script needs Python 3.8 or later.

## Use

Once installed, ask your agent:

```
排版一下这段文案：...
检查这个 README 的中英文空格
这个 "10 Gbps" 写法对吗？
```

The skill picks one of four modes from the request:

| You say | It does |
|---|---|
| "fix", "排版", or you paste text | Full pass: applies every rule, returns corrected text and a summary |
| "check", "有没有问题", "review" | Report only: lists each issue with line and rule, edits nothing |
| "is this right?", one line | Point answer in one or two sentences |
| Text with no Chinese | Typesets it as ordinary English text, without applying these rules |

## Use the check script directly

```bash
python scripts/check_typography.py README.md
cat draft.md | python scripts/check_typography.py -
python scripts/check_typography.py draft.md --json
python scripts/check_typography.py draft.md --fail-on-issue   # for CI
```

Output is a list of candidates with line numbers. Several correct constructions match a pattern, so confirm each against `references/exceptions.md` before changing it. Details in [`references/check-script.md`](references/check-script.md).

## Layout

```
cjk-typesetting/
├── SKILL.md                      When to load, the workflow, output format
├── references/
│   ├── rules.md                  12 rules with examples (load on first run)
│   ├── exceptions.md             Correct constructions that look wrong
│   ├── style-choices.md          Corner vs curly quotes, spaces around links
│   └── check-script.md           Pattern table, output format, known gaps
└── scripts/
    └── check_typography.py       Candidate finder for rules 1-8
```

`SKILL.md` is the entry point and stays short. The agent loads a reference only when the task needs it: rules on the first run, exceptions before any fix, style choices only when the text has quotes or links.

## Style choices

Two rules are not settled by convention. The skill keeps them consistent within a document instead of imposing one:

- **Quotes**: corner `「」` or curly `“”`. Follows the brand, then the region, then the document's majority.
- **Spaces around links**: with or without. Follows the document, then the source guideline's recommendation.

If your project has a preference, write it down in a `STYLE.md` or your product-marketing context file so the skill reads it first.

## Related

- [marketingskills](https://github.com/coreyhaines31/marketingskills) by Corey Haines (MIT). Its `copy-editing` skill includes this typesetting pass as Sweep 8 for Chinese copy in the [fork](https://github.com/tanis90/marketingskills/tree/feat/copy-editing-typesetting).
- [中文文案排版指北](https://github.com/sparanoid/chinese-copywriting-guidelines) by sparanoid (MIT). The source of the rules.

## License

MIT. See [LICENSE](LICENSE).
