# L02: Button and external interrupt

**Status:** done

## Goal

The button toggles LD1 through a flag set in the interrupt, with a software guard against bounce.

## Wiring

USB cable on CN1 (the ST-LINK connector). The user button B1 (PC13) and the green LED LD1 (PC7) are
both on the board; nothing else to wire.

## What I measured

- Polling the button with `HAL_Delay(500)` in the loop missed quick taps: the program is waiting in
  the delay and does not see the pin change.
- With the interrupt, three runs of 20 presses gave a raw interrupt count of **20, 20, 20**: no extra
  interrupt from bounce was seen on the board's button.
- A time lockout of **200 ms** in the main loop (`HAL_GetTick()`) works well. The counts were not
  written down again after adding it.
- Not done: the logic analyser on PC13 and the external button (both optional).
- `GPIOC->BSRR`: I read how it is written and found it in the register tree, but did not write the
  toggle myself. The code toggles LD1 with `HAL_GPIO_TogglePin`.

## Numbers

| | Value |
|---|---|
| Cycles | n/a |
| Latency | n/a |
| RAM | 1672 B (0.21 % of 768 KB), Debug build |
| Flash | 12200 B (0.58 % of 2 MB), Debug build |
| Current | n/a |

## What I learned

How to use a button as a GPIO input and also as an interrupt, how to build the loop that reads it and
drives or toggles an output pin, what bounce is, one way to guard against it in software, and some
ways used to guard against it in hardware.
