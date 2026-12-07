# CLAUDE.md

A public course repo: embedded C and C++ on the NUCLEO-U575ZI-Q, one lesson at a time. The plan is
`plan/PLAN.md`; read it first.

## Rules that are not obvious

- **This repo is public**, including the ledger and every commit message. It holds only generic
  embedded lessons. Nothing from any other project goes in.
- **The learner does the exercises.** A session builds the lesson module, stubs and check; it never
  writes the body the lesson asks the learner to write. Hints on request.
- **Teach every file before the task:** each file, command and new piece of syntax is explained
  before the learner is asked to use it. No jumps over basics.
- CubeMX output is edited only inside `USER CODE` blocks.
- Do not invent board facts, pin numbers or timings: take them from ST's documents and name the one.

## Commands

```bash
tools/build_lessons.sh     # build every lesson project
pre-commit run -a          # before every commit (includes the guide module check)
python3 -m unittest discover -s tools   # tests of the guide module check
```

The learning guide is published at https://claude.ai/artifact/P5nTmSkb5rxGHdraRyF8i9; its source is `guide/`.
Each lesson is one file in `guide/modules/`; `tools/check_guide.py` checks that every field is present.
