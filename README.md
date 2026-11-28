# Capstone Project: Make the Computer Draw a Box

**Course:** NAND to Tetris-I (ETCCNT301), Section A
**University:** K.R. Mangalam University
**Faculty:** Dr Adamya Shyam
**Name:** Disha Sharma
**Roll number:** 2501010197
**K:** 97

## My values
| Item | Value |
|---|---|
| K | 97 |
| K mod 3 = 1 | Extra assembler feature: clear error message with line number |
| K mod 4 = 1 | Box width = 16 x 2 = 32 pixels (2 words) |
| Box position | Starts at row 97, 20 rows tall |
| Start address | SCREEN + 32 x 97 = 16384 + 3104 = 19488 |

## Files
| File | What it is |
|---|---|
| `CPU.hdl`, `Memory.hdl`, `Computer.hdl` | Part A: the Hack computer |
| `assembler.py` | Part B: Hack assembler in Python |
| `Add.asm`, `Max.asm`, `Rect.asm` (+ `.hack`) | Test programs for the assembler |
| `Box.asm`, `Box.hack` | Part C: the box program and its binary |

## How to run the assembler
Needs Python 3.

```
python assembler.py Box.asm
```

This writes `Box.hack` in the same folder. If a line is wrong, it prints
messages like `Line 7: invalid instruction` and does not write a `.hack` file.

## Part A: tests (NAND2Tetris Web IDE)
CPU.tst, Memory.tst, ComputerAdd.tst, ComputerMax.tst and ComputerRect.tst all pass.
No built-in chip was used.

## Part B: assembler
- First pass: removes comments and blank lines, records label addresses.
- Second pass: converts each line to 16 bits; new variables get RAM 16, 17, 18, ...
- Output matched the official assembler for Add, Max, Rect and Pong.

## Part C: Box.asm
Reads the keyboard in a loop. A key pressed sets `color = -1` (black), no key sets
`color = 0` (white). It then paints 20 rows, 2 words per row, starting at address 19488,
moving down 32 words per row. Releasing the key paints the box white, so it disappears.

To run: load `Box.hack` in the CPU Emulator, enable the keyboard and hold any key.
