#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt.
The formula is the text a developer pastes to an AI coding agent
to ship a clean, zero-bug TypeScript app in a single pass.
"""

from pathlib import Path

FORMULA = (
    "You are a senior TypeScript engineer shipping production code. "
    "Build [APP: one-line description] for [USER: who uses it] using "
    "[STACK: runtime, framework, test runner]. "
    "Non-negotiables: strict mode on; no `any`, no `as` casts, "
    "no @ts-ignore, no `!` -- model unknowns with a discriminated "
    "union and narrow it. Every failure returns a typed Result or a "
    "named error; never swallow one or return null silently. "
    "Keep functions pure; nothing runs at import time. "
    "Write tests first -- happy path, edges, every error path -- then "
    "the smallest code that passes. "
    "Before calling it shipped, run [BUILD: tsc --noEmit], "
    "[LINT: eslint --max-warnings 0], and the full test suite -- all green, "
    "zero warnings; fix the code, never relax a rule. "
    "Prove it: paste the three green outputs, list what you tested, "
    "name one thing you left out. "
    "If a requirement is ambiguous, state your assumption in one line "
    "and keep building. Self-audit: grep the diff for `any`, `as`, and "
    "`!` -- any hit means rewrite it, never excuse it."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
