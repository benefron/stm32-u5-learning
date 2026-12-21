# L01: Blink and debug

**Status:** done

## Goal

The LED blinks and you can step through `main` with breakpoints.

## Wiring

USB cable on CN1 (the ST-LINK connector). The green LED LD1 is on the board, on pin PC7; nothing
else to wire.

## What I measured

- LD1 blinks from my own loop, which toggles the pin and waits with `HAL_Delay(1000)`.
- Ten blinks took **18.96 s** (phone stopwatch).
- A breakpoint on the toggle line stops once per pass, and `blink_count` rises by 1 each time.
- The code survives generating the project again from CubeMX.

## Numbers

| | Value |
|---|---|
| Cycles | n/a |
| Latency | n/a |
| RAM | 1664 B (0.21 % of 768 KB) |
| Flash | 12024 B (0.57 % of 2 MB); 11816 B before the blink code |
| Current | n/a |

## What I learned

Learned the basics of running the while loop program and setting the pins.
