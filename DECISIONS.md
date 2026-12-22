# Decisions record — the reasoning behind the ledger

**Level 2 of three.** `LEDGER.md` holds the *fact* of each decision (one line, generated from
the commit trailer). The *reasoning* — why, on what evidence, against what alternative — lives in
the body of the commit that carried the `Decision:` trailer (`git show <sha>`), and, when it is
bigger than a commit body, here. Level 3 — a deck script, a paper, the README's claims — is whatever audience surface
this repo has, if it has one; `.claude/ledger.conf` names it under `AUDIENCE_SURFACE=`, and it is
updated on request, never automatically.

A decision recorded here but not in the ledger is invisible to future sessions. A decision in the
ledger but not here is a verdict with no argument behind it. Write both.

**This file is append-only, and it keeps its history.** Every section is dated. A decision that is
later superseded is **never deleted and never edited**: it gains a `**Superseded by:**` line, and
the section that replaces it opens with `**Supersedes:**`. The corrections are the record — tidying
them away is the exact failure this system exists to prevent.

**How to add one.** `ledger-sync.sh` has already appended the dated fact to the **log** at the
bottom for you. Write the reasoning as a section here, newest first, using this template:

```markdown
## D-xxxxxxx · <short title> · <YYYY-MM-DD>

**Supersedes:** D-yyyyyyy · <date>      <!-- omit unless it replaces an earlier decision -->

**What was decided.** <quote the ledger entry verbatim — level 1 and level 2 must agree>

**Why.** <the evidence: numbers, measurements, the `F-`/`D-` ids that forced it. Not "it seemed
cleaner" — what was observed.>

**What was rejected.** <the alternative that was seriously considered, and the specific reason it
lost. This is the half that stops the question being re-opened in three months.>

**Where it lives.** <file:line, config key, module — where a reader verifies the decision is real>

**Ledger id + sha.** D-xxxxxxx · `<short sha>`

**Validation pending.** <what would still falsify or confirm this, or "none — settled">
```

And on the section it replaces, one line is added — nothing else changes. `ledger-sync.sh` writes
it when it applies the `Supersedes:` (it finds the section that quotes the ledger line, has the
id in its heading, or pairs the id with its sha — keep the **Ledger id + sha** line below);
write it by hand only when the tidy report says a section is still missing it:

```markdown
**Superseded by:** D-xxxxxxx (<date>, <sha>) — <the new decision's ledger line>
```

---

# Sections

<!-- newest first; written by hand -->
<!-- SECTIONS_START -->

---

# Log — every recorded decision, in order

Appended automatically by `.claude/hooks/ledger-sync.sh` from `Decision:` and `Retires:` trailers
(a section heading here should start with the same id, so the two can be checked against each other),
so level 2 always holds at least the dated fact even before anyone writes the reasoning above.
Do not hand-edit between the markers.

| Date | Id | One line | Commit |
|---|---|---|---|
<!-- DECISIONS_LOG_START -->
| 2026-12-04 | D-380e8c5 | this repo keeps a living ledger at LEDGER.md; every commit carries a ledger trailer | `975b674` |
| 2026-12-04 | D-556365b | the course is twelve lessons, L00 (install) to L11 (low power), one per session at about 15 hours a week, planned in plan/PLAN.md | `9de15d3` |
| 2026-12-04 | D-75fbefd | VS Code with ST's extension from day one, with an install lesson L00 and no CubeIDE lesson | `9de15d3` |
| 2026-12-04 | D-3e54a22 | the Mac build lesson (L09, write the CMake yourself) comes before the ring buffer lesson (L10) | `9de15d3` |
| 2026-12-04 | D-3db6180 | HAL first and no RTOS; interrupts, DMA and a main loop that sleeps | `9de15d3` |
| 2026-12-04 | D-78e9cef | the guide shows videos as cards with timestamp links, not as embedded players | `9de15d3` |
| 2026-12-07 | D-a544e43 | create the public GitHub repo stm32-u5-learning and push what is built (plan page D1) | `c7d7052` |
| 2026-12-07 | D-c0559b0 | keep no top-level CMake files until lesson L09; CI builds each lesson with CubeMX's own files (plan page D2) | `c7d7052` |
| 2026-12-07 | D-0d72fc7 | the guide is a static page that reads one JSON file per lesson, with no embedded player and no outside images | `1e68c11` |
| 2026-12-07 | D-580e31c | the L00 module is approved as written; G2 is done | `69008e9` |
| 2026-12-14 | D-5e489a7 | a lesson is one ordered flow; a reading that holds instructions is replaced by the module's own steps or told exactly what to follow | `647e624` |
| 2026-12-14 | D-a520e6b | the install uses VS Code, ST's extension (with its own compiler, CMake, Ninja, programmer and GDB server) and CubeMX; STM32CubeCLT is not installed | `f4314f5` |
| 2026-12-17 | D-8373db5 | [plan] the course is fourteen lessons, L00 (install) to L13 (low power), with DSP on blocks (L09) and STFT pass-through (L12) added and CMake, ring buffer and low power renumbered to L10, L11 and L13 | `ceb667f` |
| 2026-12-17 | D-edae84b | [plan] L00 to L03 are plain C; from L04 the application is C++ in .cpp files called from CubeMX's main.c through app_main(), with no exceptions, RTTI or heap allocation after init | `ceb667f` |
| 2026-12-17 | D-5c913c6 | [plan] the course stays without an RTOS; FreeRTOS is an optional lesson after RV1, and audio input (A1) and noise suppression (A2) are parked until Ben starts them | `ceb667f` |
| 2026-12-17 | D-da6b76a | [plan] every lesson README carries a Numbers table: cycles, latency, RAM, flash and current, n/a where not measured | `ceb667f` |
| 2026-12-17 | D-7134457 | chip and board facts come from the notebook "STM32U575 ground truth (official ST + Arm docs only)", citing the document; the older notebook is for explanations only | `785161c` |
| 2026-12-21 | D-407dac0 | [plan] the learner records ticks, comments and answers in the learning guide, and Claude writes each lesson README from them; G3 builds this before L00 and L01 continue | `2078a56` |
| 2026-12-22 | D-d5d05c5 | the learner owns a logic analyser and no current profiler; logic-analyser checks are a second check from L02, and L13 uses a multimeter (plan page D3) | `1a46c25` |
| 2026-12-22 | D-7c4714f | L02 runs poll, interrupt, bounce count, software time lockout in the main loop, then GPIOC->BSRR; videos are Samek lessons 16, 18 (optional) and 5 | `b3ece0c` |
| 2026-12-22 | D-3b99691 | Claude reads RAM and flash from its own build for each lesson's Numbers table; guide modules stop asking the learner for them | `b83da9b` |
| 2026-12-22 | D-58ebe52 | L03 runs two-LED non-blocking blink, DWT cycle count, outside clock check, SysTick, toggle cost HAL against BSRR, then 4 to 160 MHz with the same code | `233de6e` |
<!-- DECISIONS_LOG_END -->
