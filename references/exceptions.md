# Exceptions

These look like violations of the rules. They are correct. Don't "fix" them.

Read this before making any change. Most false positives from the check script come from this list.

---

## Degree and percent signs

- 角度为 90° 的角，就是直角。
- 新 MacBook Pro 有 15% 的 CPU 性能提升。

No space between the number and `°` or `%`. Rule 3 (space before a unit) does not apply to these two symbols, because they are typographically bound to the number.

Wrong to "fix" to: `90 °`, `15 %`.

---

## Product names written the official way

- 豆瓣FM
- 微信公众平台
- QQ音乐

The owner's spelling wins over the spacing rule. `豆瓣FM` has no space because that is how the product writes its own name. Rule 1 is the default, not a law that overrides the owner's spelling.

**When the official spelling is unknown:** don't guess. Flag it `[CHECK: official spelling of X]` and leave the text as is.

---

## English phrases and quotes inside Chinese text

- 乔布斯那句话是怎么说的？「Stay hungry, stay foolish.」
- 我们用的是 GitHub, not GitLab. 这句话是英文。

Punctuation that belongs to an English phrase stays half-width, even when the sentence around it is Chinese. The comma in `Stay hungry, stay foolish.` is English, so it is `,` not `，`.

**How to tell:** find the sentence the mark belongs to. If the words on both sides of the mark are English, the mark is English.

---

## English interjections at a sentence end

- 核磁共振成像（NMRI）是什么原理都不知道？JFGI!

`JFGI!` is an English interjection. Its exclamation mark belongs to it, so the mark stays half-width even though it ends a Chinese sentence.

This is rare. If the mark follows Han characters directly, it belongs to the Chinese sentence and must be full-width.

---

## Full-width digits in design comps

A poster, ad, or headline graphic with very few digits may use full-width digits (`１０００`) so they align in a fixed-width grid.

**Not allowed** in body copy, web text, emails, or documents. If the text is prose, digits are half-width.

---

## No space inside a Latin word run

- 在 LeanCloud 上

Spaces go at the Chinese boundaries. `LeanCloud` itself is never split. This also applies to hyphenated names (`Next.js`), abbreviations (`SaaS`), and version strings (`v2.3`).

---

## Code, URLs, and literals

Never alter any of these, whatever rules they appear to break:

- Inline code spans: `` `AVObject` ``, `` `foo_bar` ``
- Fenced code blocks
- URLs and file paths: `https://example.com/a,b`, `src/lib/x.y`
- HTML attributes, YAML frontmatter, JSON keys
- Email addresses, phone numbers, IDs

The spacing around a code span still applies: `围绕 \`AVObject\` 进行` has spaces outside the backticks.

---

## Numbers with slashes and ranges

- 2024/2025 财年
- 第 3-5 章
- 10–20 分钟

No space inside the number expression. Spaces only where it meets Chinese.

---

## Traditional Chinese and other scripts

The rules in this skill are written for Simplified Chinese. They carry over to Traditional Chinese with one difference: quote style. Taiwan and Hong Kong published usage treats 「」 as standard, not a project choice. See [style-choices.md](style-choices.md).

Japanese and Korean have their own conventions. Spacing between CJK and Latin carries over; punctuation rules do not. Typeset the punctuation as you would any Japanese or Korean text.
