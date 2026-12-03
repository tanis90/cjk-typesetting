# Rules

Twelve rules for Chinese and mixed Chinese-English text. Each has wrong and right examples and the reason behind it.

**Levels**

- **Ban**: fix every time.
- **Project style**: neither choice is wrong. Pick one and hold it across the page, site, and campaign. See [style-choices.md](style-choices.md).

Before fixing anything, skim [exceptions.md](exceptions.md). Several correct constructions look like violations.

---

## Spacing

### 1. Space between Chinese and Latin letters (Ban)

Chinese characters are square and even. Latin letters are narrow and uneven. Without a space, the word boundary disappears into the line.

- ✗ 在LeanCloud上，数据存储是围绕`AVObject`进行的。
- ✓ 在 LeanCloud 上，数据存储是围绕 `AVObject` 进行的。

**Fix:** one half-width space on each side of the Latin text. Covers English words, abbreviations (SaaS, API, KPI), and inline code.

### 2. Space between Chinese and numbers (Ban)

- ✗ 今天出去买菜花了5000元。
- ✓ 今天出去买菜花了 5000 元。

### 3. Space between a number and its unit (Ban)

- ✗ 我家的光纤入屋宽带有 10Gbps，SSD 一共有 20TB。
- ✓ 我家的光纤入屋宽带有 10 Gbps，SSD 一共有 20 TB。

**Exception:** no space before a degree sign or a percent sign. See exceptions.

### 4. No space next to full-width punctuation (Ban)

Full-width punctuation already carries space on both sides. A real space doubles it and leaves a visible gap.

- ✗ 刚刚买了一部 iPhone ，好开心！
- ✗ 刚刚买了一部 iPhone， 好开心！
- ✗ 嗨！ 你知道嘛？
- ✓ 刚刚买了一部 iPhone，好开心！
- ✓ 嗨！你知道嘛？

---

## Punctuation

### 5. Full-width punctuation in Chinese sentences (Ban)

Chinese sentences use Chinese punctuation: `，。！？；：` instead of `,.!?;:`.

- ✗ 嗨!你知道嘛?今天前台的小妹跟我说"喵"了哎!
- ✓ 嗨！你知道嘛？今天前台的小妹跟我说「喵」了哎！
- ✗ 核磁共振成像 (NMRI) 是什么原理都不知道? JFGI!
- ✓ 核磁共振成像（NMRI）是什么原理都不知道？JFGI！

**Fix:** convert the sentence's own punctuation to full-width. The parentheses around NMRI become full-width too, because the surrounding text is Chinese. JFGI! stays half-width: it is an English interjection (see exceptions).

**Why:** half-width punctuation in a Chinese sentence squeezes the pause to nothing. It reads as text typed in an English input method and never checked.

### 6. Half-width punctuation inside English phrases (Ban)

The punctuation belongs to the sentence it sits in. A phrase that is entirely English keeps half-width punctuation, even when the sentence around it is Chinese.

- ✓ 乔布斯那句话是怎么说的？「Stay hungry, stay foolish.」
- ✗ 乔布斯那句话是怎么说的？「Stay hungry，stay foolish。」
- ✓ 他用的是 GitHub，不是 GitLab。
- ✗ 他用的是 GitHub,不是 GitLab。

In the last pair the comma belongs to the Chinese sentence, so it is full-width. In the first pair the comma and period belong to the English quote, so they stay half-width.

### 7. No stacked punctuation (Ban)

Mainland standard usage allows it, but it breaks the line and reads as amateur.

- ✗ 她竟然对你说「喵」？？！！
- ✗ 德国队竟然战胜了巴西队！！！！！！！！
- ✓ 她竟然对你说「喵」？！
- ✓ 德国队竟然战胜了巴西队！

**Fix:** collapse a run to the one mark that carries the tone: `！`, `？`, or `？！` once.

---

## Numbers

### 8. Half-width digits (Ban)

- ✗ 这个蛋糕只卖 １０００ 元。
- ✓ 这个蛋糕只卖 1000 元。

**Exception:** a poster or design comp with very few digits may use full-width digits to align them. See exceptions.

---

## Names

### 9. Correct capitalization of proper nouns (Ban)

- ✓ 使用 GitHub 登录
- ✗ 使用 github 登录
- ✗ 使用 Github 登录

**Fix:** use the name the way the owner writes it. When in doubt, check the product's own site. A page that lowercases a partner's name reads as careless, and partners notice.

### 10. No nonstandard abbreviations (Ban)

- ✓ 我们需要一位熟悉 TypeScript、HTML5，至少理解一种框架（如 React、Next.js）的前端开发者。
- ✗ 我们需要一位熟悉 Ts、h5，至少理解一种框架（如 RJS、nextjs）的 FED。

**Fix:** write the name out, or use only the abbreviation the industry actually uses (API, SaaS, HTML). Internal shorthand (FED for front-end developer) stays inside the company.

---

## Project style

### 11. Corner quotes or curly quotes (Project style)

- 「老师，『有条不紊』的『紊』是什么意思？」
- “老师，‘有条不紊’的‘紊’是什么意思？”

The source guideline recommends corner quotes (`「」`, nested `『』`) for Simplified Chinese, on the grounds that they are unambiguous and render consistently. Mainland published usage mostly uses curly quotes (`“”`, nested `‘’`). Both are defensible. See [style-choices.md](style-choices.md).

### 12. Spaces around links (Project style)

- 请 [提交一个 issue](#) 并分配给相关同事。
- 请[提交一个 issue](#)并分配给相关同事。

Adding a space on each side of a Chinese link makes the anchor easier to see. Leaving it out keeps the sentence tight. Choose one and apply it everywhere.

**Tip:** in rendered Markdown the space is not part of the link, so the clickable area is the words only either way.

---

## Sources

Rules adapted from [中文文案排版指北](https://github.com/sparanoid/chinese-copywriting-guidelines) by sparanoid (MIT).
