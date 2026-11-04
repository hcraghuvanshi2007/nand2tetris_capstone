# Nand2Tetris Capstone Report — Make the Computer Draw a Box

## 1. Student details

- **Name:** [Your name]
- **University roll number:** [Your roll number]
- **Personal K (last two digits):** [K]
- **Course:** Nand to Tetris – I (ETCCNT301)

## 2. Box configuration

- Starting row: **K = [K]**
- Height: **20 rows**
- Width: **16 × ((K mod 4) + 1) = [width] pixels**
- Position: **left edge of the screen**

## 3. Part A — Build the Hack computer

Briefly describe how `CPU.hdl`, `Memory.hdl` and `Computer.hdl` are connected. Mention whether you reused any previously tested lab chips or built-in chips.

| Official test | Result | Screenshot |
|---|---|---|
| CPU.tst | [Pass/Fail] | [Insert screenshot] |
| Memory.tst | [Pass/Fail] | [Insert screenshot] |
| ComputerAdd.tst | [Pass/Fail] | [Insert screenshot] |
| ComputerMax.tst | [Pass/Fail] | [Insert screenshot] |
| ComputerRect.tst | [Pass/Fail] | [Insert screenshot] |

## 4. Part B — Python assembler

Explain the two passes:

1. First pass: removes comments/blank lines, records labels and their ROM addresses.
2. Second pass: translates A/C instructions into 16-bit machine code and allocates variables from RAM address 16.

- K-dependent feature (`K mod 3`): [Describe your feature]
- Test programs: Add.asm, Max.asm, Rect.asm and Pong.asm
- Output comparison with official assembler: [Record your result]

## 5. Part C — Draw a box

Explain how the program checks the keyboard, chooses black (`-1`) or white (`0`) as the fill value, and writes the required words to 20 screen rows. Mention that each screen row contains 32 words and each word represents 16 pixels.

**Screenshot of the running box:**

[Insert screenshot here]

## 6. One mistake fixed

Describe one real mistake you encountered, how you identified it, what change you made, and how you verified the fix. Do not invent a mistake; document your actual debugging process.

## 7. Conclusion

Summarize what you implemented and what you learned about the Hack CPU, memory map, machine instructions, assembler passes and screen-mapped I/O.
