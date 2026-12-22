# Project Ledger — decisions, findings, retired framings

**This is the single register.** If you want to know what was decided, what is open, or what has
already been settled and must not be re-litigated, it is here. Newest first.

**Read this before proposing anything that sounds new.** A large fraction of the entries below are
questions that were already asked and answered — sometimes answered wrongly first, then corrected.
Re-opening one costs more than reading it.

This file is an instance of the **Lore** pattern (git commit messages as a structured knowledge
protocol for AI coding agents — arXiv:2603.15566). The commit trailer is the atomic unit of
institutional knowledge; this file is the pre-digested read surface over those trailers.

---

## How to use this file

**Finding things.** Grep it. Every entry is one greppable block; the terms you would naturally
search for appear in the entry bodies deliberately.

```bash
grep -A4 '^## F-'       LEDGER.md   # all findings
grep -A4 '· OPEN ·'     LEDGER.md   # everything still open
grep -A4 '· retired ·'  LEDGER.md   # do not re-propose these
grep -B1 -A4 '<topic>'  LEDGER.md   # everything about one topic
```

**Three levels of a decision.** A decision is captured at up to three levels, each for a different
reader, and the levels must agree:

| Level | Where | Reader | What it holds |
|---|---|---|---|
| 1. Fact | **this file**, via the `Decision:` trailer of the commit that enacted it | future sessions, the injected digest | one sentence, status, evidence pointer |
| 2. Reasoning | the **body of the commit** that carried the trailer, and **`DECISIONS.md`** when it needs more room — append-only, every section dated | you, collaborators | what was decided (quoting level 1), why — the numbers and the `F-`/`D-` ids, what was rejected and why, where it lives, what validation is still pending |
| 3. Audience | *only if this repo has an audience surface* — a deck script, a paper, the README's claims. `.claude/ledger.conf` names it under `AUDIENCE_SURFACE=` | that audience | the current state. Updated **on request**; nothing rebuilds it automatically, and it never rewrites history |

The order is fixed: the trailer goes on the commit → the post-commit hook writes level 1 → `ledger-sync.sh`
appends the dated fact to level 2's log → a human writes the reasoning above it. Level 3 moves only when
you ask for it.

A decision that exists at level 1 only is a verdict with no argument behind it. A decision that exists at
level 2 only is invisible to every future session. Both are incomplete.

**Level 2 is append-only and keeps its history.** A superseded decision is never deleted and never
edited: it gains a `**Superseded by:** <ledger id> (<date>, <sha>) — …` line (the sync writes it when
it applies the `Supersedes:`), and the section that replaces it opens with `**Supersedes:** …`.
The corrections *are* the record.

**Entry format.** The header line is machine-parsed — keep it exact.

```
## <ID> · <STATUS> · <type> · <area|-> · <date>
<one or two lines of what and why>
→ <file:line evidence> · <pointer or closes-with>
```

| Field | Values |
|---|---|
| `ID` | `D-` decision · `F-` finding · `A-` action · `R-` retired framing · `N-` note/thought, then 7 hex: a content hash of the entry text (`F-3fa9c1e`), so the same entry gets the same id on every clone and branch — never a counter. Older sequential ids (`F-014`) stay valid and are never renumbered. |
| `STATUS` | `OPEN` (something to resolve) · `CLOSED` (resolved; for a decision: settled and in force) · `SUPERSEDED` (replaced — see its `⤳` line) · `STANDING` (a settled fact, a retired framing, a note) |
| `type` | `decision` · `finding` · `action` · `retired` · `note` · `thought` |
| `area` | a short workstream / component tag, or `-` if it belongs to none |
| `date` | `YYYY-MM-DD`, optionally suffixed `(recorded)`, `(from <sha>)` or `(backfilled)` |

**Date honesty.** A date is only ever one of:
- **bare** — the entry was written on that date, live.
- **`(recorded)`** — transcribed from a doc that already carried that date.
- **`(from <sha>)`** — recovered via `git log -S`, i.e. the commit that introduced the claim.
- **`(backfilled)`** — reconstructed with no better evidence; treat the date as approximate.

Never write an undecorated date onto a backfilled entry. Inventing a tidy history is the exact
failure this file exists to prevent.

**Nothing is ever deleted.** Status changes; git holds the history.

---

## How entries get here

Three capture paths, all cheap:

1. **Commit trailers.** Every commit carries one (the `commit-msg` gate checks);
   `.claude/hooks/ledger-sync.sh` reads `git log` and records any it has not seen. Vocabulary:
   ```
   Decision:   <one line>              a settled choice               -> D-…, CLOSED (in force)
   Finding:    <one line>              a settled fact / result        -> F-…, STANDING
   Opens:      <one line>              an open problem or question    -> F-…, OPEN
   Fixed:      <one line>              found and resolved right here  -> F-…, CLOSED
   Action:     <one line>              a to-do                        -> A-…, OPEN
   Closes:     F-3fa9c1e               resolves an open item or a finding -> CLOSED (a decision,
                                       retired framing or note: Supersedes: it instead)
   Retires:    <the framing>           an approach that is now dead   -> R-…, STANDING
   Supersedes: D-8b1e0d2               with a Decision: — marks the old one SUPERSEDED
   Refs:       F-3fa9c1e, D-004        relates this commit to existing entries (backlink)
   Due:        2026-10-15              modifier: a date the open item must be resolved by
   Owner:      sam                     modifier: who holds it
   Area:       hiring                  modifier: the workstream (default: the directory touched)
   Pin:        yes                     modifier: keep it in the session digest while in force
   Date:       2026-09-14              modifier: decided earlier -> `(recorded <commit date>)`
   ```
   Modifiers and Lore trailers (`Rejected:`, `Directive:`, `Constraint:`) belong to the entry
   trailer directly above them and are recorded into its body.
   **A decision that changes no file** — a direction, a priority, a call made in a meeting — is an
   empty commit: `git commit --allow-empty --only -m "decide: <subject>" -m "Decision: <one line>"`.
   It is dated, attributed, and in the log like any other.
   `.githooks/commit-msg` **rejects** a commit whose last paragraph carries none of these. The
   explicit opt-out is `Ledger: none — <reason, 3+ words>`; the escape hatch is
   `git commit --no-verify`. Merges, reverts, `fixup!`/`squash!`, `[bot]` authors and
   `EXEMPT_SUBJECTS` are exempt. `.githooks/post-commit` then syncs and commits this file itself.
2. **Checkpoint proposals.** At the end of a work chunk Claude says *"recording these: …"*; you
   approve, edit or decline.
3. **"note that …"** in chat → appended immediately as a `note` or `thought`. A thought is typed as
   a thought so it is visibly not a decision.

A digest of `OPEN` items and recent decisions is injected automatically at session start and after
compaction by `.claude/hooks/digest.sh` — so a cold session already knows this, without searching.

**Machines and branches.** Trailer-born entries are re-derived from git history on every clone
(from `SYNC_FROM` in `.claude/ledger.conf`) — there is no per-machine bookmark, so every clone
derives the same entries. Two branches or two machines inserting entries at once are merged
entry-wise by `.claude/hooks/ledger-merge.py` (`.gitattributes: merge=ledger`): no conflict,
`CLOSED` beats `OPEN`, and nothing is dropped. **Never delete an entry** — the next sync would
restore a trailer-born one. Mark it `SUPERSEDED` instead.

---

# Entries

<!-- newest first; ledger-sync.sh inserts directly below this marker -->
<!-- ENTRIES_START -->

## F-7895faf · STANDING · finding · - · 2026-12-22
at 160 MHz in voltage range 1 the STM32U575 needs 4 flash wait states (RM0456 table 54; CubeMX writes FLASH_LATENCY_4); the 3 in AN5652 figure 4 is wrong
→ commit 8bd2e26

## D-58ebe52 · CLOSED · decision · - · 2026-12-22
L03 runs two-LED non-blocking blink, DWT cycle count, outside clock check, SysTick, toggle cost HAL against BSRR, then 4 to 160 MHz with the same code
→ commit 233de6e
↔ 8bd2e26 feat(guide): add the L03 module, clock tree and timing

## F-b6006c0 · CLOSED · finding · - · 2026-12-22
L01 and L02 guide modules said SysTick drives HAL_Delay; the generated projects use TIM17 as the HAL tick
→ commit 233de6e

## F-973df7e · STANDING · finding · - · 2026-12-22
tools/build_lessons.sh needs the STM32Cube extension's bundled compiler on PATH; a plain shell does not have it
→ commit 38dc895

## F-c4495ac · STANDING · finding · - · 2026-12-22
three runs of 20 presses of the board button gave raw interrupt counts of 20, 20, 20, so no bounce was seen on it
→ commit b83da9b

## D-3b99691 · CLOSED · decision · - · 2026-12-22
Claude reads RAM and flash from its own build for each lesson's Numbers table; guide modules stop asking the learner for them
→ commit b83da9b

## F-d7bde0d · CLOSED · finding · guide/modules · 2026-12-22
L02 step 7 named a USER CODE block that CubeMX did not generate; block 0 above main() is used instead
→ commit ca657f2

## F-a3c335f · STANDING · finding · guide · 2026-12-22
Zio CN8 pin 14 is D49 = PF3 (plain I/O), pin 7 is 3V3, pins 11 and 13 are GND (UM2861 Table 16)
→ commit 960656b

## F-d8d7ed9 · STANDING · finding · - · 2026-12-22
PC13 is on ST morpho connector CN11 pin 23, GND on CN11 pins 19, 20, 22 (UM2861 Table 19); headers unsoldered by default
→ commit 3f0664d

## D-7c4714f · CLOSED · decision · plan/tasks · 2026-12-22
L02 runs poll, interrupt, bounce count, software time lockout in the main loop, then GPIOC->BSRR; videos are Samek lessons 16, 18 (optional) and 5
→ commit b3ece0c
↔ 3f0664d feat(L02): build the button and interrupt guide module

## F-118913c · STANDING · finding · plan/tasks · 2026-12-22
the NUCLEO-U575ZI-Q user button B1 is PC13, active high, with a 100 kohm pull-down and a 100 nF filter on the board (UM2861 7.6); this HAL has Rising and Falling EXTI callbacks and no single HAL_GPIO_EXTI_Callback
→ commit 5a9fff7

## F-7f0dbe0 · STANDING · finding · - · 2026-12-22
forward then inverse arm_rfft_fast_f32 (CMSIS-DSP 1.10.0, STM32Cube_FW_U5 1.9.0) returns the input; the inverse divides by N (Mac run, error 2.4e-7)
→ commit 1272d86

## F-9aa67d6 · OPEN · finding · - · 2026-12-22
a 256-point forward arm_rfft_q15 run on a Mac needed 8 bits of upscaling where Arm's format table says 7; L09 checks it on the board
→ commit 1272d86

## D-d5d05c5 · CLOSED · decision · plan · 2026-12-22
the learner owns a logic analyser and no current profiler; logic-analyser checks are a second check from L02, and L13 uses a multimeter (plan page D3)
→ commit 1a46c25

## F-47c6ab1 · STANDING · finding · - · 2026-12-21
L00 and L01 run on the board; L01 blink build uses 1664 B RAM and 12024 B flash
→ commit 333bc4a

## F-78a03e7 · STANDING · finding · - · 2026-12-21
[guide] saved step records are keyed by the step's number, so inserting or removing a step in a lesson with saved answers moves them to another step
→ commit 073f8d4

## F-bbe2277 · STANDING · finding · lessons/L00_toolchain · 2026-12-21
[lessons] the U575 board's ST-LINK showed on the Mac's USB but did not answer with the first cable and port; it worked on a Windows PC, and on the Mac with a USB-A to micro-USB cable through a hub (cable and port changed together, so which fixed it is unknown)
→ commit c03ecad

## F-cb8ada0 · CLOSED · finding · - · 2026-12-21
[tools] pre-commit refused lesson commits because its fixers edited CubeMX output and check-json rejected VS Code's commented launch.json
→ commit 4c0e5e0

## D-407dac0 · CLOSED · decision · - · 2026-12-21
[plan] the learner records ticks, comments and answers in the learning guide, and Claude writes each lesson README from them; G3 builds this before L00 and L01 continue
→ commit 2078a56

## D-7134457 · CLOSED · decision · plan · 2026-12-17
chip and board facts come from the notebook "STM32U575 ground truth (official ST + Arm docs only)", citing the document; the older notebook is for explanations only
→ commit 785161c

## F-5ca825a · STANDING · finding · plan · 2026-12-17
the STM32U575 has ADC1 (14-bit) and ADC4 (12-bit) and no ADC2 (DS13737 table 15)
→ commit 785161c

## F-166e0b6 · STANDING · finding · plan · 2026-12-17
the STM32U575 has a 4-Kbyte data cache for external memory only; internal SRAM bypasses it, so DMA buffers there need no cache handling (RM0456 section 9.3)
→ commit 785161c

## F-d9e898d · CLOSED · finding · plan · 2026-12-17
no notebook source yet on Hann overlap-add, the q15 FFT number formats, or C++ cost on microcontrollers (needed by L12, L09 and L04)
→ commit 785161c
✓ closed by 1272d86 docs(T00): list every learning source and fill the notebook gaps

## D-8373db5 · CLOSED · decision · - · 2026-12-17
[plan] the course is fourteen lessons, L00 (install) to L13 (low power), with DSP on blocks (L09) and STFT pass-through (L12) added and CMake, ring buffer and low power renumbered to L10, L11 and L13
→ commit ceb667f

## D-edae84b · CLOSED · decision · - · 2026-12-17
[plan] L00 to L03 are plain C; from L04 the application is C++ in .cpp files called from CubeMX's main.c through app_main(), with no exceptions, RTTI or heap allocation after init
→ commit ceb667f

## D-5c913c6 · CLOSED · decision · - · 2026-12-17
[plan] the course stays without an RTOS; FreeRTOS is an optional lesson after RV1, and audio input (A1) and noise suppression (A2) are parked until Ben starts them
→ commit ceb667f

## D-da6b76a · CLOSED · decision · - · 2026-12-17
[plan] every lesson README carries a Numbers table: cycles, latency, RAM, flash and current, n/a where not measured
→ commit ceb667f

## F-e70282f · STANDING · finding · - · 2026-12-17
[plan] LD1 (green) is PC7, LD2 (blue) PB7 and LD3 (red) PG2 in ST's NUCLEO-144 board driver; the NotebookLM notebook answers PB7 for LD1, which is wrong for this board
→ commit ceb667f

## F-b763221 · CLOSED · finding · - · 2026-12-17
[plan] the notebook has no source on the CMSIS-DSP FFT functions, on Hann overlap-add, or the manuals RM0456 and UM2861; T00 adds them before L09 and L12 are built
→ commit ceb667f
✓ closed by 785161c docs(plan): use the official-documents notebook for facts; fix the ADC and cache rows

## F-a06cbbe · OPEN · finding · guide/modules · 2026-12-15
why the Mac did not list the ST-LINK probe while the learner tried to debug (cable, port or connector not yet established)
→ commit 7da8252
↔ c03ecad feat(L00): add the L00 CubeMX project and the lesson README

## F-8561ef4 · STANDING · finding · guide/modules · 2026-12-15
the first build button press after configuring prints "ninja: no work to do" and no memory table, because the configure step already built the project
→ commit 58d5f7c

## F-ebde080 · STANDING · finding · guide/modules · 2026-12-15
the extension configured the L00 project without showing a Project Setup tab, so that tab is optional
→ commit e4dce4f

## F-6622d9e · STANDING · finding · guide/modules · 2026-12-15
CubeMX 6.19 asks about TrustZone after the board is chosen and then shows a Board Project Options window with the BSP items (LD1, LD2, LD3, button, virtual COM port) and a Generate demonstration code box, all items unticked by default
→ commit c693159

## F-5aaddae · CLOSED · finding · guide/modules · 2026-12-15
whether an empty project (demonstration code off, nothing ticked) leaves main.c free of BSP calls
→ commit c693159
✓ closed by e4dce4f docs(guide): the Project Setup tab is optional in L00 and L01
↔ e4dce4f docs(guide): the Project Setup tab is optional in L00 and L01

## D-a520e6b · CLOSED · decision · - · 2026-12-14
the install uses VS Code, ST's extension (with its own compiler, CMake, Ninja, programmer and GDB server) and CubeMX; STM32CubeCLT is not installed
→ commit f4314f5

## F-5361044 · STANDING · finding · - · 2026-12-14
on the learner's Mac the extension keeps its compiler, CMake, Ninja, programmer, GDB server and ST-LINK upgrader under ~/Library/Application Support/stm32cube/bundles, and none of them is on the shell PATH
→ commit f4314f5

## F-c819f6a · OPEN · finding · - · 2026-12-14
whether STM32CubeCLT is needed by any later lesson, and how to run the extension's stlink-upgrader bundle
→ commit f4314f5

## D-5e489a7 · CLOSED · decision · - · 2026-12-14
a lesson is one ordered flow; a reading that holds instructions is replaced by the module's own steps or told exactly what to follow
→ commit 647e624

## F-b955dc0 · STANDING · finding · - · 2026-12-14
answering Yes to default mode in the board selector makes main.c call BSP_LED_Init and switch all three LEDs on, and leaves no LD1_Pin in main.h
→ commit 647e624

## F-cc5db2e · STANDING · finding · - · 2026-12-14
VS Code's first CMake run failed because arm-none-eabi-gcc was not on the search path, though the project built by hand with ST's bundle folder on the path
→ commit 647e624

## F-6eb3f0c · OPEN · finding · - · 2026-12-14
whether registering the folder as an STM32Cube project (Project Setup, Configure) is what fixes the compiler-not-found failure, and whether answering No gives a clean pinout
→ commit 647e624

## A-3a5f6e4 · CLOSED · action · - · 2026-12-14
convert the L00 module to the flow layout
→ commit 647e624
✓ closed by 333bc4a docs(plan): close G3, L00 and L01; write the L01 README

## D-580e31c · CLOSED · decision · plan · 2026-12-07
the L00 module is approved as written; G2 is done
→ commit 69008e9

## D-0d72fc7 · CLOSED · decision · - · 2026-12-07
the guide is a static page that reads one JSON file per lesson, with no embedded player and no outside images
→ commit 1e68c11

## F-37add6c · STANDING · finding · - · 2026-12-07
PLAN.md named UM2839 for the board tour, but UM2839 is the manual of the B-U585I-IOT02A Discovery kit; the NUCLEO-U575ZI-Q manual is UM2861 (Rev 10, March 2025)
→ commit 1e68c11

## F-720842c · CLOSED · finding · - · 2026-12-07
the L00 and L01 steps are untested on the board; whether CubeMX accepts a lesson folder that already holds a README, and whether it names its presets Debug and Release, are still unchecked
→ commit 1e68c11
✓ closed by 333bc4a docs(plan): close G3, L00 and L01; write the L01 README

## F-ab01e79 · STANDING · finding · plan · 2026-12-07
the first CI run on GitHub passed both jobs (lint and firmware); the only warning is that the v4/v5 actions run on Node 20, which GitHub is retiring
→ commit 40f3e4c

## D-a544e43 · CLOSED · decision · - · 2026-12-07
create the public GitHub repo stm32-u5-learning and push what is built (plan page D1)
→ commit c7d7052

## D-c0559b0 · CLOSED · decision · - · 2026-12-07
keep no top-level CMake files until lesson L09; CI builds each lesson with CubeMX's own files (plan page D2)
→ commit c7d7052

## D-556365b · SUPERSEDED · decision · plan · 2026-12-04
the course is twelve lessons, L00 (install) to L11 (low power), one per session at about 15 hours a week, planned in plan/PLAN.md
→ commit 9de15d3
⤳ superseded by D-8373db5, D-edae84b, D-5c913c6, D-da6b76a in ceb667f docs(plan): fourteen lessons, C++ from L04, block processing and STFT lessons

## D-75fbefd · CLOSED · decision · plan · 2026-12-04
VS Code with ST's extension from day one, with an install lesson L00 and no CubeIDE lesson
→ commit 9de15d3

## D-3e54a22 · CLOSED · decision · plan · 2026-12-04
the Mac build lesson (L09, write the CMake yourself) comes before the ring buffer lesson (L10)
→ commit 9de15d3

## D-3db6180 · CLOSED · decision · plan · 2026-12-04
HAL first and no RTOS; interrupts, DMA and a main loop that sleeps
→ commit 9de15d3

## D-78e9cef · CLOSED · decision · plan · 2026-12-04
the guide shows videos as cards with timestamp links, not as embedded players
→ commit 9de15d3

## F-7f78936 · STANDING · finding · plan · 2026-12-04
a YouTube player frame inside an artifact page fails with Error 153; whether a plain link opens YouTube is not confirmed
→ commit 9de15d3

## F-2d7c810 · OPEN · finding · - · 2026-12-04
should this repo carry its own CMake presets before lesson L09, where the learner writes them
→ commit 95709af

## D-380e8c5 · CLOSED · decision · - · 2026-12-04
this repo keeps a living ledger at LEDGER.md; every commit carries a ledger trailer
→ commit 975b674
