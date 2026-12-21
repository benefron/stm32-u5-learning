# L00: Install and check the toolchain

**Status:** done

## Goal

VS Code sees the board; an empty CubeMX project builds and flashes.

## Wiring

USB cable on CN1 (the ST-LINK connector); jumpers as shipped.

## What I measured

- The empty project builds and flashes from VS Code.
- After a firmware update, the board's ST-LINK (the debug probe built into the board) reports
  firmware **V3J18M12**.
- The board's supply voltage, read by the probe: **3.29 V**.

Tool versions (read on 2026-12-21):

| Tool | Version |
|---|---|
| VS Code | 1.151.0 |
| STM32 VS Code extension | 3.12.0 |
| STM32CubeMX | 6.19 |
| GNU tools for STM32 (compiler) | 15.3.1+st.1 |
| CMake | 4.4.3+st.1 |
| Ninja | 1.13.2+st.1 |
| STM32CubeProgrammer | 2.24.0+st.1 |
| ST-LINK GDB server | 7.14.0+st.2 |

## Numbers

| | Value |
|---|---|
| Cycles | n/a |
| Latency | n/a |
| RAM | 1664 B (0.21 % of 768 KB) |
| Flash | 11784 B (0.56 % of 2 MB) |
| Current | n/a |

From the memory table the build prints (ROM there is the flash):

```text
Memory region         Used Size  Region Size  %age Used
          RAM:        1664 B       768 KB      0.21%
          ROM:       11784 B         2 MB      0.56%
        SRAM4:           0 B        16 KB      0.00%
```

## What I learned

- How to install the tools, and how to build and flash a program to the board.
- How to tell a board fault from a cable or computer fault. On the Mac, the board appeared on USB
  but its ST-LINK did not answer, while the same board worked on a Windows PC. It worked on the Mac
  after I switched to a USB-A to micro-USB cable through a hub. The cable and the port changed
  together, so which of the two fixed it is not known.
- How to update the ST-LINK firmware.
