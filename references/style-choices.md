# Style choices

Two rules in the source guideline are listed as disputed. Neither option is wrong Chinese. The job is consistency: pick one, record it, and hold it across the page, the site, and the campaign. A document that mixes both is the problem, not the choice.

Load this file only when the document uses quotation marks or Markdown links.

---

## Quote style

### The two options

| Style | Marks | Nested | Example |
|---|---|---|---|
| Corner | `「」` | `『』` | 「老师，『有条不紊』的『紊』是什么意思？」 |
| Curly | `“”` | `‘’` | “老师，‘有条不紊’的‘紊’是什么意思？” |

### What each side argues

**Corner quotes.** Unambiguous: opening and closing marks look different, so a quote spanning a line break is easy to follow. They render the same in every CJK font. The source guideline recommends them for Simplified Chinese on these grounds.

**Curly quotes.** This is what Mainland published usage mostly uses, and what most readers in Mainland China expect in formal text. The national standard (GB/T 15834) specifies them.

Both arguments are sound. Neither makes the other wrong.

### How to decide

In order:

1. **Follow the brand.** If the existing copy uses one style, keep it. Check the product-marketing context file or a style guide if one exists.
2. **Follow the region.** Traditional Chinese for Taiwan or Hong Kong: corner quotes are standard, not a choice. Simplified Chinese for Mainland: curly is the common default.
3. **Follow the document.** If a document already uses one style for most of its quotes, apply that one to the rest.
4. **If nothing decides it:** use corner quotes for Simplified Chinese, per the source guideline, and say so in the summary.

### What counts as mixing

- A document that uses `「」` in one paragraph and `“”` in another.
- A quote opened with `「` and closed with `”`.
- Straight quotes `"` used as Chinese quotation marks. These are never correct in Chinese text; convert to whichever style the document uses.

### What does not count

- An English phrase inside Chinese text that uses English quotes: `他说的 "ship it" 是什么意思？` The English quote belongs to the English phrase.
- Apostrophes in English words: `don't`, `it's`. Not quotation marks.

---

## Spaces around links

### The two options

- 请 [提交一个 issue](#) 并分配给相关同事。
- 请[提交一个 issue](#)并分配给相关同事。

### What each side argues

**With spaces.** The anchor stands out from the surrounding text, so the reader sees what is clickable before rendering. Consistent with rule 1: link text in a different script gets a space, same as any Latin text.

**Without spaces.** The sentence reads as one unit. In rendered output the link is already colored and underlined, so the extra space is redundant.

### How to decide

1. **Follow the document.** Count each style. Apply the majority.
2. **Follow the source guideline's recommendation** if the document is new: add the spaces. It is listed as the guideline's own preferred usage.
3. Say which you chose in the summary.

### Scope

This rule is about links whose anchor text is Chinese (`[提交一个 issue]`). A link whose anchor is entirely Latin (`[GitHub](#)`) already gets spaces under rule 1, and that is not a style choice.

---

## Recording the choice

When a brand has no style guide, write the decision down so the next document matches. Add it to the product-marketing context file or a `STYLE.md`:

```markdown
## Typography
- Quotes: curly “” (Mainland default)
- Links: no surrounding spaces
```

Then future runs of this skill read that file first and skip the decision step.
