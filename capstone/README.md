# Nand2Tetris Capstone — Make the Computer Draw a Box

This folder contains the capstone implementation files described in the course handout.

> **Important:** `config.py` currently contains the sample value `K = 0`. Replace it with the last two digits of your own university roll number before generating or submitting the personalized box program.

## 1. Files

| File | Purpose |
|---|---|
| `CPU.hdl` | Hack CPU: instruction decoding, ALU control, destinations and jumps |
| `ALU.hdl` | 16-bit Hack ALU used by the CPU |
| `Memory.hdl` | RAM16K, Screen and Keyboard memory map |
| `Computer.hdl` | Connects ROM32K, CPU and Memory |
| `PC.hdl` | Program counter helper used by `CPU.hdl` |
| `assembler.py` | Two-pass Hack assembler: labels, variables, A- and C-instructions |
| `generate_box.py` | Generates `Box.asm` from the personal K value |
| `config.py` | Set your personal K value once |
| `Box.asm` | Sample generated program (K = 00 until personalized) |
| `Box.hack` | Sample machine-code output (K = 00 until personalized) |
| `report_template.md` | 3–4 page report content checklist/template |

## 2. Set your personal K

Open `config.py` and change:

```python
K = 0  # TODO: CHANGE THIS
```

to the last two digits of your university roll number. Example: roll number `2501420041` means `K = 41`.

The box is configured as follows:

- Starting row: `K`
- Height: 20 rows
- Width: `16 * ((K % 4) + 1)` pixels
- Left edge: first screen word (x = 0)

## 3. Generate and assemble Box.asm

Open a terminal in this `capstone` folder and run:

```bash
python generate_box.py
python assembler.py Box.asm
```

You can also pass K explicitly without changing `config.py`:

```bash
python generate_box.py --k 41
python assembler.py Box.asm --k 41
```

The assembler writes `Box.hack` beside `Box.asm`.

## 4. K-dependent assembler feature

The assembler selects the required feature from `K % 3`:

| K mod 3 | Feature |
|---:|---|
| 0 | Writes predefined symbols, labels and allocated variables to `symbols.txt` |
| 1 | Reports invalid instructions with their original source line numbers |
| 2 | Prints a warning if a label is declared more than once; the first declaration is retained |

Variables are allocated beginning at RAM address 16. Labels point to the ROM address of the next instruction. Comments (`//`) and blank lines are ignored.

## 5. HDL dependencies and simulation

`CPU.hdl` uses the included `ALU.hdl`, the standard built-in `Register` chip and the local `PC.hdl` helper. The ALU and PC use standard logic/arithmetic chips such as `Mux16`, `Not16`, `And16`, `Add16`, `Or8Way` and `Inc16`. `Memory.hdl` uses `RAM16K`, `Screen` and `Keyboard`. `Computer.hdl` uses `ROM32K`.

If your earlier lab repository already contains verified ALU/PC implementations, you may use those versions instead of the included helpers, keeping the chip interfaces unchanged. Do not overwrite your earlier lab files without keeping a backup.

Run the official tests supplied with your Nand2Tetris course environment:

- `CPU.tst`
- `Memory.tst`
- `ComputerAdd.tst`
- `ComputerMax.tst`
- `ComputerRect.tst`

Take a screenshot of every successful test. The official `.tst` and `.cmp` support files are not included in this bundle; use the versions supplied with your course tools.

For Part C, assemble the generated `Box.asm` using `assembler.py`, then load `Box.hack` in the CPU Emulator. Ensure the standard screen and keyboard devices are available.

## 6. Suggested workflow

1. Put this `capstone` folder inside your existing lab GitHub repository.
2. Open `CPU.hdl`, `Memory.hdl` and `Computer.hdl` in HardwareSimulator; use the included ALU/PC helpers or your own verified lab versions.
3. Set K in `config.py`.
4. Run the five official HDL tests and save screenshots.
5. Generate `Box.asm` and assemble it using your assembler.
6. Open `Box.hack` in the CPU Emulator and verify key-press draw / key-release erase.
7. Fill in `report_template.md`, add screenshots, and prepare for the viva.

## 7. Git commands

From the root of your existing repository:

```bash
git add capstone
git commit -m "Add Nand2Tetris capstone project"
git push
```

Only commit `Box.asm`, `Box.hack` and `symbols.txt` after regenerating them for your actual K.
