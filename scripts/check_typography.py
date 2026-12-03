#!/usr/bin/env python3
"""Find CJK typesetting issues in a file or stdin.

Usage:
    python check_typography.py FILE [FILE ...]
    cat FILE | python check_typography.py -
    python check_typography.py FILE --json
    python check_typography.py FILE --skip-code

Exit code is 0 when the run completes, regardless of how many issues it
finds. Use --fail-on-issue to get exit code 1 when anything is found.
"""

import argparse
import json
import re
import sys
from pathlib import Path

HAN = r"\u4e00-\u9fff\u3400-\u4dbf"
FW_PUNCT_CLOSE = "，。！？；：、）」』】"
FW_PUNCT_OPEN = "（「『【"
LATIN = "A-Za-z"
DIGIT = "0-9"

# (id, rule, description, pattern)
PATTERNS = [
    ("han-latin", 1, "Han followed by Latin letter with no space",
     rf"[{HAN}][{LATIN}]"),
    ("latin-han", 1, "Latin letter followed by Han with no space",
     rf"[{LATIN}][{HAN}]"),
    ("han-digit", 2, "Han followed by digit with no space",
     rf"[{HAN}][{DIGIT}]"),
    ("digit-han", 2, "Digit followed by Han with no space",
     rf"[{DIGIT}][{HAN}]"),
    ("digit-unit", 3, "Digit followed by Latin unit with no space",
     rf"[{DIGIT}][{LATIN}]"),
    ("space-before-fw", 4, "Space before full-width punctuation",
     rf" [{FW_PUNCT_CLOSE}]"),
    ("space-after-fw", 4, "Space after full-width punctuation",
     rf"[{FW_PUNCT_OPEN}] "),
    ("hw-comma", 5, "Half-width comma between Han characters",
     rf"[{HAN}],[{HAN}]"),
    ("hw-period", 5, "Half-width period between Han characters",
     rf"[{HAN}]\.[{HAN}]"),
    ("hw-bang", 5, "Half-width ! or ? after Han",
     rf"[{HAN}][!?]"),
    ("stacked", 7, "Stacked terminal punctuation",
     r"！{2,}|？{2,}|[！？]{3,}"),
    ("fw-digit", 8, "Full-width digit",
     r"[０-９]"),
]

CODE_SPAN = re.compile(r"`[^`\n]*`")
FENCE = re.compile(r"^\s*(```|~~~)")


def strip_code_spans(line: str) -> str:
    """Blank out inline code so its contents are never flagged."""
    return CODE_SPAN.sub(lambda m: " " * len(m.group(0)), line)


def find_issues(lines):
    out = []
    for n, text in lines:
        for pid, rule, desc, pat in PATTERNS:
            for m in re.finditer(pat, text):
                out.append({
                    "line": n,
                    "rule": rule,
                    "id": pid,
                    "desc": desc,
                    "text": text.strip(),
                    "match": m.group(0),
                })
    return out


def read_stdin_lines():
    """Yield (line_number, text) from stdin, forced to UTF-8."""
    data = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    for n, raw in enumerate(data.splitlines(), 1):
        yield n, raw


def find_issues(lines, skip_code=True):
    out = []
    for n, text in lines:
        if skip_code:
            text = strip_code_spans(text)
        for pid, rule, desc, pat in PATTERNS:
            # One entry per distinct matched text, with how often it occurs.
            counts = {}
            for m in re.finditer(pat, text):
                counts[m.group(0)] = counts.get(m.group(0), 0) + 1
            for hit, cnt in sorted(counts.items()):
                out.append({
                    "line": n,
                    "rule": rule,
                    "id": pid,
                    "desc": desc,
                    "match": hit,
                    "count": cnt,
                })
    return out


def main():
    ap = argparse.ArgumentParser(description="Find CJK typesetting issues.")
    ap.add_argument("files", nargs="*", help="Files to check; '-' or none for stdin")
    ap.add_argument("--json", action="store_true", help="Output JSON")
    ap.add_argument("--no-skip-code", dest="skip_code", action="store_false",
                    default=True, help="Also check inside code spans and fenced blocks")
    ap.add_argument("--fail-on-issue", action="store_true",
                    help="Exit 1 if any issue is found")
    a = ap.parse_args()

    issues = []
    if not a.files or a.files == ["-"]:
        issues = find_issues(read_stdin_lines(), a.skip_code)
    else:
        for f in a.files:
            p = Path(f)
            if not p.exists():
                print(f"error: {f} not found", file=sys.stderr)
                sys.exit(2)
            in_fence = False
            lines = []
            for n, raw in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                if a.skip_code and FENCE.match(raw):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                lines.append((n, raw))
            for it in find_issues(lines, skip_code=a.skip_code):
                it["file"] = str(p)
                issues.append(it)

    if a.json:
        print(json.dumps(issues, ensure_ascii=False, indent=2))
    else:
        by_rule = {}
        for it in issues:
            by_rule[it["rule"]] = by_rule.get(it["rule"], 0) + 1
        for it in issues:
            loc = f"{it['file']}:" if it.get("file") else ""
            cnt = f" x{it['count']}" if it.get("count", 1) > 1 else ""
            print(f"{loc}L{it['line']:<4} rule {it['rule']:<2} {it['id']:<15} {it['match']}{cnt}")
        print("")
        print(f"{len(issues)} candidate(s). Rule counts: {dict(sorted(by_rule.items()))}")
        print("Candidates, not errors. Confirm each against references/exceptions.md.")

    if a.fail_on_issue and issues:
        sys.exit(1)


if __name__ == "__main__":
    main()
