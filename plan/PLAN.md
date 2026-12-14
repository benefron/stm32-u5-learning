# Plan: learning embedded C and C++ on the STM32U575

## Report

**Why.** Learn embedded development properly on the NUCLEO-U575ZI-Q board (an STM32U575
microcontroller, Arm Cortex-M33 core), from a blinking LED to low-power modes, and keep the work as
a public portfolio.

**What we build.**
1. Twelve lessons, L00 (install the tools) to L11 (low power), one folder each in `lessons/`.
2. A learning-guide page (`guide/`): videos, reading, concepts and the files to fill in.
3. CI (a check GitHub runs on every push) that checks the files and builds every lesson.

**How we will know it worked.** Each lesson ends with something observable on the board or the Mac,
written down in that lesson's README.

**Decided.** VS Code with ST's extension from day one; HAL (ST's ready-made driver library) first;
no RTOS (a task scheduler); videos appear as cards with links; about 15 hours a week.

**Still to decide.** D3 on the plan page: which measuring tools you own (a logic analyser, a current meter). D1 (push) and D2 (no top-level CMake yet) are decided.

## Page

https://claude.ai/artifact/Ksk2psizQSYXjAzaiHZHKy (private; source `plan/index.html`). This file wins when they
disagree. ArtifactData collections: `tasks` (`{status}`, id = task id) and `decisions`
(`{chosen, saved_at}`, id `D1`...).

**Learning guide:** https://claude.ai/artifact/P5nTmSkb5rxGHdraRyF8i9 (private; source `guide/`, one data file per lesson in
`guide/modules/`, listed in `modules/index.json`). To republish, publish `guide/index.html` with `url` set to that link and
`files` = `app.js` and `modules/*.json`; copy them into the scratchpad first when the session is in another repository.

## Rules

- **Context:** ~150k per session; do not start a task above ~110k. One task per session.
- **Models:** Opus does reviews and decisions; Sonnet builds lessons and routine docs; Haiku
  mechanical steps. If the running model is not the task's, say so and stop.
- **This repo is public**, ledger and commit messages included. Only generic embedded work.
- **The learner does the exercises.** A session builds the module, stubs and check, then stops.
- **Teach every file before the task:** explain each file, command and new syntax before it is used.
- **A lesson is one ordered flow** (Ben, 2026-12-14): numbered steps, with explanations and
  videos/readings ("Extra", needed or optional, with when to open) placed at the step where they help.
  A reading that holds instructions is never left to the learner: the module says what to follow, or
  carries a local version of the steps. Each step says what you should see and what to do if not.
  Details in CLAUDE.md; the module checker enforces the shape.
- **Subagents:** read-only searches only.
- **Go first** for push, merge, and deleting branches or files.
- **Scope:** an idea outside the plan becomes one line in `ISSUES_TO_REVISIT.md`.
- **Sources:** open every link in a browser before it enters the guide. Take board facts from ST's
  documents and name the document.

## Tasks

| id | what (one line) | model | status |
|---|---|---|---|
| R1 | Create this repo: ledger, lesson folders, README, licence, file checks, CI, plan and page | Sonnet | done |
| G2 | Guide skeleton with video cards; modules L00 and L01; read the video lengths | Sonnet | done |
| L00 | Install and check the toolchain (learner does it; learner OKs the module) | learner | todo |
| L01 | CubeMX project in VS Code, blink, debug | Sonnet builds, learner does | todo |
| T00 | `guide/resources.json` and the notebook sources; correct the notebook's ADC4 answer | Opus | todo |
| L02 | Button and external interrupt | Sonnet builds, learner does | todo |
| L03 | Clock tree and timing | Sonnet builds, learner does | todo |
| L04 | UART | Sonnet builds, learner does | todo |
| L05 | Timers | Sonnet builds, learner does | todo |
| RV0 | Checkpoint review of the code and the pace | Opus | todo |
| L06 | ADC single read | Sonnet builds, learner does | todo |
| L07 | DMA | Sonnet builds, learner does | todo |
| L08 | Timer-triggered ADC | Sonnet builds, learner does | todo |
| L09 | Write the CMake yourself, add a Mac build and a first test | Sonnet builds, learner does | todo |
| L10 | Ring buffer and UART DMA out | Sonnet builds, learner does | todo |
| L11 | Low-power basics | Sonnet builds, learner does | todo |
| RV1 | Foundations review: README, CI, tags | Opus | todo |

## Course

Each lesson: **watch** (a video, with the chapters to watch), **read** (one short source),
**concept** (plain explanation), **build** (files to fill in, stubs given), **check** (something
observable), **ask the notebook** (stored questions). A tag marks each finished lesson.

| L | Topic and build (done when) | Watch / read | C++ |
|---|---|---|---|
| L00 | **Install:** VS Code + ST's extension (it installs its own compiler, CMake, Ninja, programmer and GDB server; STM32CubeCLT is not needed), CubeMX; ST-LINK firmware update; board tour (manual UM2861). Done: VS Code sees the board; an empty CubeMX → CMake project builds and flashes | [ST U5 workshop 02](https://www.youtube.com/watch?v=bmXRWJN1LVM); ST community posts "CMake integration in STM32CubeMX" and "VS Code extension v2.0.0 or newer"; [TechnikWeber/stm32-workflow](https://github.com/TechnikWeber/stm32-workflow) | none |
| L01 | **Blink:** CubeMX → CMake project, SWD (the programming link) debug with breakpoints. Done: LED blinks; step through `main`; edits only inside `USER CODE` | [Hymel Pt 1](https://www.youtube.com/watch?v=hyZS2p1tW-g) (2019, other board and tool: watch for the ideas); notebook "Migrating from Arduino to STM32" | fixed-width integers (cppreference; Kormányos 3.2 not checked) |
| L02 | **Button + EXTI** (external interrupt), debouncing. Done: button toggles the LED through a flag set in the interrupt | notebook "STM32 Embedded C HAL Development Skill Guide" | struct vs class (Learn C++ 14.2; Core Guidelines C.2) |
| L03 | **Clock tree**, SysTick, timing without `HAL_Delay`. Done: toggle period measured | [ST "Cube Tools in practice"](https://www.youtube.com/playlist?list=PLnMKNibPkDnE3c_Ja734geXtlifXE5oaN) (clock chapter); U5 clock-controller presentation | references vs pointers (Learn C++ 12.3) |
| L04 | **UART printf** over the debug probe's serial port; non-blocking send; DMA receive with idle line. Done: numbers in a Mac terminal and a Python reader | [MaJerle UART + DMA](https://github.com/MaJerle/stm32-usart-uart-dma-rx-tx) (pattern; older HAL names) | `constexpr` basics |
| L05 | **Timers:** tick interrupt, PWM output, input capture. Done: PWM on a pin, period measured | ST "Cube Tools" playlist; [Phil's Lab #136](https://www.youtube.com/watch?v=MqbJTj0Cw6o) (maybe) | templates (Kormányos 5.1) |
| L06 | **ADC single read** (potentiometer): sampling time, reference, resolution. ADC1/ADC2 are 14-bit, ADC4 is 12-bit (ST ADC-DAC training PDF). Done: printed voltage matches a multimeter | [ST U5 training: ADC DAC](https://www.youtube.com/watch?v=iAucCnMAF9s); [AN2834](https://st.com/resource/en/application_note/cd00211314-how-to-optimize-the-adc-accuracy-in-the-stm32-mcus-stmicroelectronics.pdf); Hymel ADC article | `std::array` / `std::span` |
| L07 | **DMA** (hardware copies without the processor): memory to memory, then ADC with a circular, self-linked GPDMA node; half and full callbacks. Done: buffer fills, callbacks counted | [workshop 06](https://www.youtube.com/watch?v=jKOhRfb3gvk); [workshop 08](https://www.youtube.com/watch?v=_hX6pN2jgYM); [AN5593](https://www.st.com/resource/en/application_note/an5593-how-to-use-the-gpdma-for-stm32-mcus-stmicroelectronics.pdf); [MaJerle U5 DMA](https://stm32f4-discovery.net/2022/08/stm32u5-uart-with-dma/); ControllersTech multi-channel DMA (Re60MW2xNmM, older style) | `volatile`, data shared with interrupts (Core Guidelines CP.200) |
| L08 | **Timer-triggered ADC** (TRGO, the timer's trigger output) at a set rate. Done: sample rate verified | workshop 08; [ControllersTech: external trigger](https://controllerstech.com/stm32-adc-part-7-external-trigger-source-selection/) (other chip families); ST community "STM32U5A5 ADC to SRAM via GPDMA linked list" | `volatile` continued |
| L09 | **Write the CMake yourself:** `CMakeLists.txt`, presets, toolchain file, Ninja; add a Mac build with a first test; regenerate from CubeMX safely; HAL vs LL (the lower-level library). Done: the project builds and debugs from VS Code and a Mac test builds from the same core files | [MaJerle CMake tutorial](https://github.com/MaJerle/stm32-cube-cmake-vscode) (older); [Firmtronics macOS](https://www.youtube.com/watch?v=JogKig9NUiM); [ST VS Code: install to debug](https://www.youtube.com/watch?v=aWMni01XGeI); [ST series part 1](https://www.youtube.com/watch?v=1UZMAHAK3Ts); Memfault "Unit Testing with Mocks"; [Ben Saks: simulating hardware in C++](https://www.youtube.com/watch?v=zqHvN8xpuKY) | project structure |
| L10 | **Ring buffer** (a fixed-size queue that wraps around) + UART DMA out; Python capture and plot. Own `SpscRing<T,N>` with `std::atomic`, tested on the Mac. The U575 has an instruction cache and no data cache (AN5652, read through a secondary copy: confirm). Done: Mac tests pass; no lost samples at the chosen rate; drop counter works | [Samek 20](https://youtu.be/3ha72Y8pyD4), [Samek 21](https://youtu.be/AoLLKbvEY8Q); [Rigtorp](https://rigtorp.se/ringbuffer/); embeddedsoft.net "Lock-free ring buffers" (unknown author: cross-check with Arm documents) | RAII (resources freed automatically) |
| L11 | **Low power:** Sleep, Stop 2, wake by button or low-power timer; measure current. Done: a current figure at the IDD jumper | [AN5652](https://www.st.com/resource/en/application_note/an5652-how-to-optimize-power-consumption-on-stm32u5-mcus-stmicroelectronics.pdf), [AN5645](https://www.st.com/resource/en/application_note/an5645-stm32u5-series-power-optimization-using-lpbam-stmicroelectronics.pdf), [AN5816](https://www.st.com/resource/en/application_note/an5816-how-to-build-a-lpbam-application-on-stm32u5-mcus-using-stm32cubemx-stmicroelectronics.pdf); LPBAM videos [1](https://www.youtube.com/watch?v=JchJbXC2Gvc), [14](https://www.youtube.com/watch?v=tAOwcGIJKnE); [ST wiki: power measurement](https://wiki.st.com/stm32mcu/wiki/Power_consumption_measurement); CubeMonitor-Power (COOi_BiPE5U) | none |

**Checks without a logic analyser:** L03 reads the DWT cycle counter (a free-running CPU clock
counter) in the debugger; L05 wires the PWM pin into a second timer's input capture; L08 counts DMA
callbacks over a 10 s window timed by another timer. A logic analyser, if there is one, is a second
check.

**Pitfalls, each made a lesson check:** 3.3 V logic only (5 V destroys pins); edit CubeMX output only
inside `USER CODE` blocks; interrupt handlers set flags and do no heavy work or `HAL_Delay`; data
shared between DMA and the processor needs a completion flag; peripherals lose settings after Stop
modes.

**Pace (a guess until tried):** one lesson per 2-3 hour session; 4-5 weeks at 15 hours a week.
Re-pace after L03 from how long it really took.

**Not yet verified:** every link in L00 and L01 was opened in G2 (2026-12-07). The links in L02 to L11 were
confirmed by one search pass only, and most ST PDFs were seen only in a search index. Open each before it enters the guide.
The L00 and L01 steps themselves are untested on the board until the learner runs them.

## Close-out (every session)

1. Run the task's checks (`tools/build_lessons.sh`, `pre-commit run -a`).
2. Commit with a ledger trailer.
3. Write the brief's session log; tick its done-when items; set the status above.
4. Update the page (`tasks` rows in ArtifactData; republish if this file changed).
5. Say in two lines what was done and what is next on which model.

## Restart prompt

```
Continue the stm32-u5-learning plan. Read /Users/benefron/stm32-u5-learning/plan/PLAN.md, then do the first task that is not done. Read only that task's file. Record any decisions saved on the plan page first. Follow PLAN.md for model, context budget and close-out.
```
