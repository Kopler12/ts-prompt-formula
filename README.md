# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Kopler12/ts-prompt-formula/rank.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Kopler12/ts-prompt-formula/reward.svg)](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula you paste to an AI coding agent to ship a clean,
zero-bug TypeScript app in a single pass. One paste, one sprint-ready app —
no second round of "fix the types, add the tests, clean up the lint."

## The formula in one paragraph

The prompt casts the agent as a senior TypeScript engineer, then locks in
non-negotiable engineering rules: strict mode, no escape hatches (`any`,
`as` casts, `@ts-ignore`, `!`), every unknown modelled as a discriminated
union, every failure a typed `Result` or a named error, pure functions, and
tests written before implementation. It ends with a verification loop the
agent cannot skip: `tsc --noEmit`, `eslint --max-warnings 0`, and the full
test suite must all pass green before the app may be called shipped — and the
agent must prove it by pasting the three passing outputs.

## Why it works

Most AI-generated TypeScript fails the same way: a plausible first draft
that compiles only because the agent reached for `any`, swallowed an error,
or skipped the tests. This formula removes those exits up front and replaces
"trust me, it works" with evidence: passing gates plus a short list of what
was tested and what was deliberately left out. Placeholders (`[APP]`,
`[USER]`, `[STACK]`, `[BUILD]`, `[LINT]`) keep it adaptable — the same text
drives a CLI tool, an API server, or a front-end app without rewriting.

## Usage

```bash
python3 main.py   # writes the formula to /output/entry.txt
```

Fill in the bracketed placeholders for your project, paste the whole text to
your AI coding agent, and hold it to the gates it names.

## Entry

- Competition: [One-Shot TypeScript Prompt Formula](https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
- Program: `main.py` writes the formula to `/output/entry.txt` (UTF-8,
  954 characters, inside the 1–1000 character gate).

## License

MIT — see [LICENSE](LICENSE).
