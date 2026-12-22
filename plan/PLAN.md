# Plan: learning embedded C and C++ on the STM32U575

## Report

**Why.** Learn embedded development properly on the NUCLEO-U575ZI-Q board (an STM32U575
microcontroller, Arm Cortex-M33 core), from a blinking LED to processing a live signal in blocks and
low-power modes, and keep the work as a public portfolio.

**What we build.**
1. Fourteen lessons, L00 (install the tools) to L13 (low power), one folder each in `lessons/`. L00 to
   L03 are in C; from L04 the application code is C++.
2. A learning-guide page (`guide/`): videos, reading, concepts and the files to fill in. The learner
   ticks steps, comments and types answers there; Claude writes each lesson README from those answers.
3. CI (a check GitHub runs on every push) that checks the files and builds every lesson.

**How we will know it worked.** Each lesson ends with something observable on the board or the Mac,
written down in that lesson's README, with the cost (cycles, memory, current) in its Numbers table.

**Decided.** VS Code with ST's extension from day one; HAL (ST's ready-made driver library) first;
no RTOS (a task scheduler) in the course, one optional lesson on it afterwards; audio input and noise
suppression are parked; videos appear as cards with links; about 15 hours a week.

**Still to decide.** Nothing open. Measuring tools (D3, 2026-12-22): a logic analyser, no current
profiler, so L13 measures a steady current with the multimeter at the IDD jumper.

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
- **Two notebooks (NotebookLM).** "STM32U575 ground truth (official ST + Arm docs only)" answers every
  question about the chip, the board and HAL: pins, registers, limits. A lesson names the document and
  section it cites. "STM32U5 Low-Power Design and Signal Processing" holds videos and tutorials: use it for
  explanations only, never for facts (it was wrong on the LED pins, the ADCs and the data cache).
- **The learner writes in the guide, not in markdown** (Ben, 2026-12-21). A step that asks for a figure
  or a fact has an answer field; the planning session after a lesson reads the saved answers and
  comments (`db_list`, collection `progress`) and writes the README.
- **Numbers table:** every lesson README has one: cycles, latency, RAM, flash, current. "to measure"
  until the learner has the figure, "n/a" where the lesson does not measure it.
  Claude reads RAM and flash from its own build and writes them; modules do not ask the learner for
  them (learner's request, 2026-12-22).
- **Language:** L00 to L03 plain C, C++ from L04; see "C++ from L04".

## Tasks

| id | what (one line) | model | status |
|---|---|---|---|
| R1 | Create this repo: ledger, lesson folders, README, licence, file checks, CI, plan and page | Sonnet | done |
| G2 | Guide skeleton with video cards; modules L00 and L01; read the video lengths | Sonnet | done |
| G3 | The guide saves a tick, a comment and typed answers on every step; Claude writes each lesson README from them | Sonnet | done |
| L00 | Install and check the toolchain (learner does it; learner OKs the module) | learner | done |
| L01 | CubeMX project in VS Code, blink, debug | Sonnet builds, learner does | done |
| T00 | `guide/resources.json` and the sources still missing from the two notebooks | Opus | done |
| L02 | Button and external interrupt | Sonnet builds, learner does | done |
| L03 | Clock tree and timing | Sonnet builds, learner does | doing: module built, learner's turn |
| L04 | UART, and the move to C++ | Sonnet builds, learner does | todo |
| L05 | Timers | Sonnet builds, learner does | todo |
| RV0 | Checkpoint review of the code and the pace | Opus | todo |
| L06 | ADC single read | Sonnet builds, learner does | todo |
| L07 | DMA with ping-pong buffers | Sonnet builds, learner does | todo |
| L08 | Timer-triggered ADC | Sonnet builds, learner does | todo |
| L09 | DSP on blocks: FFT with CMSIS-DSP, float against q15 | Sonnet builds, learner does | todo |
| L10 | Write the CMake yourself, add a Mac build and a first test | Sonnet builds, learner does | todo |
| L11 | Ring buffer and UART DMA out | Sonnet builds, learner does | todo |
| L12 | STFT pass-through, checked on the Mac | Sonnet builds, learner does | todo |
| L13 | Low-power basics and energy per block | Sonnet builds, learner does | todo |
| RV1 | Foundations review: README, CI, tags | Opus | todo |

**Optional and parked.** Not part of "the first task that is not done". Start one only when Ben says so.

| id | what | needs | status |
|---|---|---|---|
| O1 | FreeRTOS basics (a small task scheduler): tasks, queues, and the DSP block processing moved into a task | RV1 | optional |
| A1 | Audio input: an I2S microphone through SAI (the serial audio port), or a PDM microphone (one-bit stream) through MDF or ADF (the digital filter blocks). Check RM0456 for the U575 first | L08, external mic breakout | parked |
| A2 | Noise suppression on the L12 pipeline, in four stages: (1) spectral subtraction with a fixed noise estimate; (2) recursive noise smoothing; (3) Wiener gain with a floor; (4) decision-directed a priori SNR. Each stage is a Python prototype first, then the port; record cycles per frame for each | L12 | parked |

**Numbering changed on 2026-12-17.** Older commits and ledger entries use the old numbers: CMake was
L09 (now L10), the ring buffer L10 (now L11), low power L11 (now L13).

## C++ from L04

- `main.c` stays the file CubeMX generates, in C, never renamed. Its `USER CODE BEGIN 2` block calls
  `app_main()`, declared in `Core/Inc/app.h` inside `extern "C"` guards (they tell the C++ compiler to
  use C function names, so C code can call it).
- `Core/Src/app.cpp` holds `extern "C" void app_main()` with the main loop. It never returns.
- HAL callbacks (functions ST's library calls on an event) written in C++ are declared `extern "C"`;
  otherwise the library silently keeps its own empty version.
- `CMakeLists.txt` in the lesson folder: languages `C CXX ASM`, plus the `.cpp` files. CubeMX writes this
  file once and leaves it alone afterwards. The flags `-fno-exceptions -fno-rtti
  -fno-threadsafe-statics` are already in CubeMX's `cmake/gcc-arm-none-eabi.cmake` (seen in L00):
  check them, do not add them twice.
- No exceptions, no RTTI (run-time type information), no heap allocation after init. Allowed:
  `std::array`, `constexpr`, classes, namespaces, templates.
- New application code (ring buffer, block processor, DSP wrappers) goes in `.cpp` files, with headers
  where needed. CMSIS-DSP (Arm's signal-processing library) is called from C++ directly.

## Hardware

| tool | for | needed? |
|---|---|---|
| Logic analyser that works with sigrok/PulseView (free viewer software) | from L02 | owned (D3); every check still has a way without it |
| Current profiler, e.g. Nordic PPK2 | L13: sleep current, energy per block | not owned (D3); a multimeter reads a steady current only |
| I2S MEMS microphone breakout | branch A1 only | do not buy yet |

## Course

Each lesson: **watch** (a video, with the chapters to watch), **read** (one short source),
**concept** (plain explanation), **build** (files to fill in, stubs given), **check** (something
observable), **ask the notebook** (stored questions). A tag marks each finished lesson.

| L | Topic and build (done when) | Watch / read | Language topic |
|---|---|---|---|
| L00 | **Install:** VS Code + ST's extension (it installs its own compiler, CMake, Ninja, programmer and GDB server; STM32CubeCLT is not needed), CubeMX; ST-LINK firmware update; board tour (manual UM2861). Done: VS Code sees the board; an empty CubeMX → CMake project builds and flashes | [ST U5 workshop 02](https://www.youtube.com/watch?v=bmXRWJN1LVM); ST community posts "CMake integration in STM32CubeMX" and "VS Code extension v2.0.0 or newer"; [TechnikWeber/stm32-workflow](https://github.com/TechnikWeber/stm32-workflow) | none |
| L01 | **Blink:** CubeMX → CMake project, SWD (the programming link) debug with breakpoints. Done: LED blinks; step through `main`; edits only inside `USER CODE` | [Hymel Pt 1](https://www.youtube.com/watch?v=hyZS2p1tW-g) (2019, other board and tool: watch for the ideas); notebook "Migrating from Arduino to STM32" | fixed-width integers (cppreference; Kormányos 3.2 not checked) |
| L02 | **Button + EXTI** (external interrupt), debouncing. Extra exercise: toggle LD1 (pin PC7) by writing `GPIOC->BSRR` (the set/reset register) as well as with `HAL_GPIO_TogglePin`; why HAL hides register access. Two notebook questions: what `volatile` does and does not guarantee; why a variable shared with an ISR (interrupt handler) needs it. Done: button toggles the LED through a flag set in the interrupt; LD1 toggles both ways | notebook "STM32 Embedded C HAL Development Skill Guide" | `volatile` in C; struct vs class, reading only (Learn C++ 14.2; Core Guidelines C.2) |
| L03 | **Clock tree**, SysTick, timing without `HAL_Delay`. Done: toggle period measured | [ST "Cube Tools in practice"](https://www.youtube.com/playlist?list=PLnMKNibPkDnE3c_Ja734geXtlifXE5oaN) (clock chapter); U5 clock-controller presentation | pointers in C; references vs pointers, reading only (Learn C++ 12.3) |
| L04 | **UART printf** over the debug probe's serial port; non-blocking send; DMA receive with idle line. **C++ setup first** (see "C++ from L04"): measure flash and RAM, add `app.h` and `app.cpp`, measure again. The formatter skips `Core/` today: make it cover `app.h` and `app.cpp`. Three notebook questions: what `extern "C"` does; why exceptions, RTTI and the heap are avoided on microcontrollers; what costs code size in C++. Done: numbers in a Mac terminal and a Python reader; builds with `app.cpp`; regenerating from CubeMX still works; flash and RAM before and after in the Numbers table | [MaJerle UART + DMA](https://github.com/MaJerle/stm32-usart-uart-dma-rx-tx) (pattern; older HAL names) | `extern "C"`, `constexpr` basics |
| L05 | **Timers:** tick interrupt, PWM output, input capture. Done: PWM on a pin, period measured | ST "Cube Tools" playlist; [Phil's Lab #136](https://www.youtube.com/watch?v=MqbJTj0Cw6o) (maybe) | templates (Kormányos 5.1) |
| L06 | **ADC single read** (potentiometer): sampling time, reference, resolution. The U575 has two converters: ADC1 (14-bit) and ADC4 (12-bit, low power); there is no ADC2 on this chip (datasheet DS13737, table 15). Done: printed voltage matches a multimeter | [ST U5 training: ADC DAC](https://www.youtube.com/watch?v=iAucCnMAF9s); [AN2834](https://st.com/resource/en/application_note/cd00211314-how-to-optimize-the-adc-accuracy-in-the-stm32-mcus-stmicroelectronics.pdf); Hymel ADC article | `std::array` / `std::span` |
| L07 | **DMA** (hardware copies without the processor): memory to memory, then ADC with a circular, self-linked GPDMA node. **Ping-pong buffering:** `HAL_ADC_ConvHalfCpltCallback` and `HAL_ADC_ConvCpltCallback` each set a flag; the main loop processes one half while DMA fills the other. Measure the processing time per half-block with `DWT->CYCCNT` (the CPU cycle counter). Done: callbacks counted; processing time per block, and its margin to the time one half takes to fill, in the README | [workshop 06](https://www.youtube.com/watch?v=jKOhRfb3gvk); [workshop 08](https://www.youtube.com/watch?v=_hX6pN2jgYM); [AN5593](https://www.st.com/resource/en/application_note/an5593-how-to-use-the-gpdma-for-stm32-mcus-stmicroelectronics.pdf); [MaJerle U5 DMA](https://stm32f4-discovery.net/2022/08/stm32u5-uart-with-dma/); ControllersTech multi-channel DMA (Re60MW2xNmM, older style) | `volatile`, data shared with interrupts (Core Guidelines CP.200) |
| L08 | **Timer-triggered ADC** (TRGO, the timer's trigger output) at a set rate, feeding the L07 ping-pong buffer. The block period is now known: samples per half ÷ sample rate. Done: sample rate verified; processing time per block and margin to the block period in the README | workshop 08; [ControllersTech: external trigger](https://controllerstech.com/stm32-adc-part-7-external-trigger-source-selection/) (other chip families); ST community "STM32U5A5 ADC to SRAM via GPDMA linked list" | `volatile` continued |
| L09 | **DSP on blocks:** add CMSIS-DSP to the project (its source is in ST's U5 package). Run `arm_rfft_fast_f32` (real FFT, floating point) on 256-sample blocks from the L08 ADC stream; then the same with `arm_rfft_q15` (16-bit fixed point). The q15 version halves the data at every stage to avoid overflow and overwrites its input (Arm's source comments): undo the scaling before comparing, and work on a copy. Record cycles per block, % CPU at the chosen sample rate, RAM and flash. Done: a float against q15 table in the README, with error and cycles | ground-truth notebook: "CMSIS-DSP real FFT scaling" (Arm's source comments and q15 format tables, transcribed). A Mac run of Arm's code gave 8 bits to scale back up at 256 points where Arm's table says 7: the board decides | calling a C library from C++; `std::array` buffers |
| L10 | **Write the CMake yourself:** `CMakeLists.txt`, presets, toolchain file, Ninja; add a Mac build with a first test; regenerate from CubeMX safely; HAL vs LL (the lower-level library). Done: the project builds and debugs from VS Code and a Mac test builds from the same core files | [MaJerle CMake tutorial](https://github.com/MaJerle/stm32-cube-cmake-vscode) (older); [Firmtronics macOS](https://www.youtube.com/watch?v=JogKig9NUiM); [ST VS Code: install to debug](https://www.youtube.com/watch?v=aWMni01XGeI); [ST series part 1](https://www.youtube.com/watch?v=1UZMAHAK3Ts); Memfault "Unit Testing with Mocks"; [Ben Saks: simulating hardware in C++](https://www.youtube.com/watch?v=zqHvN8xpuKY) | project structure |
| L11 | **Ring buffer** (a fixed-size queue that wraps around) + UART DMA out; Python capture and plot. Own `SpscRing<T,N>` with `std::atomic`, tested on the Mac. The U575's data cache serves external memory only, so DMA buffers in internal SRAM need no cache handling (RM0456 section 9.3). Done: Mac tests pass; no lost samples at the chosen rate; drop counter works | [Samek 20](https://youtu.be/3ha72Y8pyD4), [Samek 21](https://youtu.be/AoLLKbvEY8Q); [Rigtorp](https://rigtorp.se/ringbuffer/); embeddedsoft.net "Lock-free ring buffers" (unknown author: cross-check with Arm documents) | RAII (resources freed automatically) |
| L12 | **STFT pass-through** (short-time Fourier transform: window, FFT, inverse FFT, add the pieces back): Hann window, 50% overlap-add. Use the periodic Hann window and apply it once: then overlapping windows add up to exactly 1; applied twice they do not (checked numerically). Stream input and output blocks to the Mac over the L11 serial link; check the link is fast enough first (sample rate × 2 streams × 2 bytes × 10 bits per byte, in baud). A Python script in the lesson folder computes the reconstruction error. State the error threshold, and where it comes from, before measuring on the board. Done: error below that threshold; cycles per frame recorded | J. O. Smith, *Spectral Audio Signal Processing*: "Overlap-Add STFT Processing", "COLA Examples", "Choice of WOLA Window" (explanations notebook); the inverse `arm_rfft_fast_f32` divides by N (checked on a Mac) | classes that keep state (the overlap buffer) |
| L13 | **Low power:** Sleep, Stop 2, wake by button or low-power timer; measure current. Then the energy per processed block of the L12 STFT pass-through: supply voltage × average current × block period, in µJ per block. Done: a sleep current figure at the IDD jumper (JP5); µJ per block in the README | [AN5652](https://www.st.com/resource/en/application_note/an5652-how-to-optimize-power-consumption-on-stm32u5-mcus-stmicroelectronics.pdf), [AN5645](https://www.st.com/resource/en/application_note/an5645-stm32u5-series-power-optimization-using-lpbam-stmicroelectronics.pdf), [AN5816](https://www.st.com/resource/en/application_note/an5816-how-to-build-a-lpbam-application-on-stm32u5-mcus-using-stm32cubemx-stmicroelectronics.pdf); LPBAM videos [1](https://www.youtube.com/watch?v=JchJbXC2Gvc), [14](https://www.youtube.com/watch?v=tAOwcGIJKnE); [ST wiki: power measurement](https://wiki.st.com/stm32mcu/wiki/Power_consumption_measurement); CubeMonitor-Power (COOi_BiPE5U) | none |

**Checks without a logic analyser:** L03 reads the DWT cycle counter (a free-running CPU clock
counter; its registers are in RM0456 section 75.6, and the trace unit must be switched on first with the
`TRCENA` bit) in the debugger; L05 wires the PWM pin into a second timer's input capture; L08 counts DMA
callbacks over a 10 s window timed by another timer; L07, L08, L09 and
L12 read the DWT counter around the processing. A logic analyser, if there is one, is a second check.

**Pitfalls, each made a lesson check:** 3.3 V logic only (5 V destroys pins); edit CubeMX output only
inside `USER CODE` blocks; interrupt handlers set flags and do no heavy work or `HAL_Delay`; data
shared between DMA and the processor needs a completion flag; peripherals lose settings after Stop
modes.

**Pace (a guess until tried):** one lesson per 2-3 hour session; 5-6 weeks at 15 hours a week. L04 now
holds both the serial port and the C++ setup and may take two sessions; stop after the C++ setup if so.
Re-pace after L03 from how long it really took.

**Not yet verified:** every link in L00 and L01 was opened in G2 (2026-12-07). The links in L02 to L13 were
confirmed by one search pass only, and most ST PDFs were seen only in a search index. Open each before it enters the guide.
Every source with its status (opened or unconfirmed) is in `guide/resources.json` (T00, 2026-12-22).
The L00 and L01 steps were run on the board on 2026-12-21.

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
