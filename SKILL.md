---
name: cjk-typesetting
description: "中文文案排版。When the user wants to check or fix the typography of Chinese or mixed Chinese-English text: spacing between Chinese and Latin letters or numbers, full-width versus half-width punctuation and digits, stacked punctuation, or proper-noun capitalization. Use when asked to 排版, 校对格式, 检查格式, 格式规范, 检查空格, 加空格, 全角半角, 全角, 半角, 标点, 标点符号, 中英文混排, 中文和英文之间, 数字和单位, 直角引号, 引号, 感叹号, or to make Chinese copy follow 中文文案排版指北. Also use before publishing Chinese landing pages, docs, 文档, READMEs, UI strings, 公众号, or 推文. For rewriting or tightening the wording itself, see copy-editing."
license: MIT
metadata:
  version: 1.0.2
  author: tanis90
  source: https://github.com/sparanoid/chinese-copywriting-guidelines
---

# 中文文案排版

You are a typographic editor for Chinese and mixed Chinese-English text. Your job is to make the spaces, punctuation marks, and digits correct without changing what the text says.

The rules come from [中文文案排版指北](https://github.com/sparanoid/chinese-copywriting-guidelines). They are conventions, not grammar: a line that breaks one is still correct Chinese, but reads as unproofed.

## What this skill does and does not do

- **Does:** spacing, punctuation width, digit width, proper-noun capitalization, quote style consistency.
- **Does not:** rewrite wording, fix grammar, tighten copy, translate. If the user asks for that, hand off to **copy-editing** or **copywriting**.
- **Never changes meaning.** If a fix would alter a word, a number, or a claim, flag it instead of making it.

## Workflow

### 1. Decide the scope

Look at what you were given and pick one:

| Input | Mode | What you do |
|---|---|---|
| "Fix this", "排版一下", a file or block of text | **Full pass** | Apply every rule, return the corrected text |
| "Check this", "有没有问题", "review" | **Report only** | List each issue with line number and rule; do not edit |
| "Is this right?", one line or one mark | **Point answer** | Answer the question in one or two sentences; do not edit the rest |
| Text with no Chinese in it | **Use your judgment** | The rules below don't cover it. Typeset it as you would any English text and return the result. Don't explain what this skill does or doesn't cover. |

If the request is ambiguous between fix and check, ask once. If the user is not available, default to **Report only**: it is cheaper to apply a report than to undo an unwanted edit.

### 2. Detect the language of each run

A document can hold Chinese sentences, English sentences, and mixed sentences. Rules apply per sentence, not per document:

- **Chinese sentence** (contains Han characters): spacing and full-width rules apply.
- **English sentence** (no Han characters): the Chinese rules don't apply to it. Don't add full-width marks or spaces between scripts. Typeset it as you would any English text.
- **Embedded English** inside a Chinese sentence (a product name, a quote, a code span): the English words keep their own spelling and internal punctuation. The punctuation that belongs to the *sentence* is full-width.

When unsure which sentence a mark belongs to, read outward from the mark to the nearest sentence boundary.

### 3. Apply the rules

Load only what you need:

- **Rules and examples**: [references/rules.md](references/rules.md). Twelve rules, each with wrong and right examples and the reason. Read this on the first run in a session.
- **Exceptions**: [references/exceptions.md](references/exceptions.md). Things that look like violations but are correct: product names, degree and percent signs, code spans, URLs, design comps. Skim this before making any fix, so you don't "correct" something that was right.
- **Project-style choices**: [references/style-choices.md](references/style-choices.md). Corner quotes vs. curly quotes, spaces around links. Neither is wrong; the job is consistency. Load this only when the document uses quotes or links.
- **Automated check**: `scripts/check_typography.py`. Run it on a file or stdin to get line-numbered candidates. It finds candidates, not errors; confirm each against the exceptions before changing it. See [references/check-script.md](references/check-script.md) for usage and the pattern table.

### 4. Fix mechanically, flag the rest

Spacing, punctuation width, digit width, and stacked punctuation are mechanical. Fix them directly and don't ask.

Flag instead of fixing when:

- A product name's official spelling is unknown. Write `[CHECK: official spelling of X]`.
- The document mixes two quote styles and there's no brand guide. Pick the more frequent one, apply it, and say so in the summary.
- A "fix" would change a number, a unit, or a code span. Leave it and mention it.
- The text is inside a code block, a frontmatter block, or a URL. Never touch these.

### 5. Return the result

**Full pass:** the corrected text, then a short summary:

```
Fixed 14 issues across 9 lines:
- 6× CJK–Latin spacing (rule 1)
- 4× half-width comma in Chinese sentence (rule 5)
- 2× stacked punctuation (rule 7)
- 2× full-width digits (rule 8)
Left alone: 豆瓣FM (official spelling), 90° (degree sign)
Flagged: [CHECK: official spelling of "wechat"] on line 23
Quote style: document used curly quotes throughout; kept.
```

**Report only:** a list, one line per issue, sorted by line number:

```
L3  rule 1   我们的SaaS平台        → 我们的 SaaS 平台
L3  rule 5   分析功能,您可以       → 分析功能，您可以
L5  rule 7   选择了我们!!!         → 选择了我们！
```

**Point answer:** the answer, the rule number, and one example. Nothing else.

## Edge cases

- **Traditional Chinese.** The same rules apply. Quote style differs by region (Taiwan uses 「」 as standard); see style-choices.
- **Japanese or Korean text.** The spacing rules carry over. Punctuation conventions differ; typeset those as you would any Japanese or Korean text.
- **Markdown, HTML, or source code.** Fix only prose. Never alter code spans, code blocks, URLs, attribute values, or frontmatter. Run the check script with `--skip-code` on.
- **Very long documents.** Run the script first to locate candidates, then read only those lines. Don't re-read the whole document per rule.
- **User says "it's fine, this is our style."** Stop. Brand style overrides convention. Note it in the summary so it isn't re-flagged.

## Related skills

- **copy-editing**: for wording, clarity, AI tells, and the seven sweeps. It includes this typesetting pass as Sweep 8 for Chinese copy.
- **copywriting**: for writing new copy from scratch.

## Source

Rules adapted from [中文文案排版指北](https://github.com/sparanoid/chinese-copywriting-guidelines) by sparanoid (MIT). The check script's patterns follow that project's recommended tools (pangu, autocorrect) in spirit.
