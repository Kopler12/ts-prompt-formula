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
    "no @ts-ignore, no `!` -- model every unknown with a discriminated "
    "union and narrow it. Every failure returns a typed Result or throws "
    "a named error; never swallow errors, never return null silently. "
    "Keep functions pure; no side effects at import time. "
    "Write tests first for the happy path, the edges, and every error "
    "path, then the smallest code that passes. "
    "Before calling it shipped, run [BUILD: tsc --noEmit], "
    "[LINT: eslint --max-warnings 0], and the full test suite -- all green, "
    "zero warnings; fix the code, never relax a rule. "
    "Prove it: paste the three passing outputs, list what you tested, "
    "and name one thing you deliberately left out. "
    "If a requirement is ambiguous, state your assumption in one line "
    "and keep building."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
