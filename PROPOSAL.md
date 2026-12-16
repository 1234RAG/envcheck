# Proposal: Missing and empty variable validation for envcheck
Author: Rixsixojaev Abdujabbor (@1234RAG)
Project: envcheck (MIT), issue #1
Option: your own project

## Problem
Developers and students setting up local projects struggle with silent runtime crashes when `.env` files miss required keys from `.env.example` or contain empty values. Manual comparison is slow and error-prone. I will build `envcheck` to validate `.env` against `.env.example`, document it with runnable examples, and cover it with automated tests.

## Objective (SMART)
By Dec 25: implement `.env` validation detecting missing, empty, and extra keys in `envcheck` (closes #1), write 5+ passing `pytest` tests (normal, edge, and invalid inputs), and add complete `README.md` documentation with examples in one PR; review 1 classmate's PR.

## Scope
- **IN:** CLI parser (`--env`, `--example`, `--strict`), `.env` parser, detection of missing/empty/extra keys, 5+ `pytest` tests, `README.md` with runnable examples and `--help` text
- **OUT:** Secret encryption, cloud secret managers, third-party runtime dependencies (Python standard library only + `pytest` for testing)
- **COULD:** Add `--json` output flag if time allows

## Milestones
- **Dec 7:** Choose project idea and draft proposal
- **Dec 11:** Proposal approved; initialize repository with MIT `LICENSE`, base `README.md`, and issues
- **Dec 14:** Create feature branch and open draft PR with core code (Part A)
- **Dec 18:** Add 5+ `pytest` tests (Part C) and full documentation/examples (Part B)
- **Dec 21:** Submit review with 5+ line comments on a classmate's PR (Part D)
- **Dec 25:** Address feedback on my PR and submit final links

## Risks & plan B
- **Complex `.env` syntax (multiline quotes, escaped characters)**
  -> Support standard `KEY=VALUE` lines, comments (`#`), and quoted single-line values; drop `--json` (Could-have) if time is tight.
- **Invalid file paths or malformed lines cause crashes**
  -> Add explicit file existence and syntax checks with dedicated `pytest` tests.
