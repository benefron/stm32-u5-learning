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
- **A lesson is one ordered flow** (Ben, 2026-12-14). Module JSON uses `flow`: numbered steps, with
  explain boxes just before the step that needs them and videos and readings ("Extra", marked needed
  or optional, with when to open them) at the step where they help. A reading that holds instructions
  is never left for the learner to follow alone: the module says exactly what to follow and what to
  ignore, or carries its own local version of the steps. Every step has "you should see" and, where it
  can fail, "if not". Write the steps from what the tools really produced (read the learner's
  generated project and logs), not from memory.
- **The learner writes in the guide, never in markdown** (Ben, 2026-12-21): a step that asks for a figure
  has an answer field in the module; after a lesson, Claude writes its README from the saved answers and
  comments (`db_list`, collection `progress`, on the guide artifact).
- CubeMX output is edited only inside `USER CODE` blocks. Exception from L04: the lesson's own
  `CMakeLists.txt`, which CubeMX writes once.
- L00 to L03 are plain C; from L04 application code is C++ in `.cpp` files, called from `main.c` through
  `app_main()`. The rules are in `plan/PLAN.md`, "C++ from L04".
- Do not invent board facts, pin numbers or timings: take them from ST's documents and name the one.

## Commands

```bash
# Outside VS Code, first put the extension's own compiler on PATH (it is not there by default):
#   ~/Library/Application Support/stm32cube/bundles/gnu-tools-for-stm32/<version>/bin
tools/build_lessons.sh     # build every lesson project
pre-commit run -a          # before every commit (includes the guide module check)
python3 -m unittest discover -s tools   # tests of the guide module check
```

The learning guide is published at https://claude.ai/artifact/P5nTmSkb5rxGHdraRyF8i9; its source is `guide/`.
Each lesson is one file in `guide/modules/`; `tools/check_guide.py` checks that every field is present.
