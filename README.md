# Nand2Tetris Capstone — K.R. Mangalam University

**Roll Number:** 2501420001 | **K = 01** | **Course:** ETCCNT301 (Nand to Tetris – I)

This repository contains the `capstone/` directory for the Hack computer HDL, two-pass Python assembler, and personalized box-drawing program.

![alt text](<WhatsApp Image 2026-11-29 at 6.31.05 PM.jpeg>)


![alt text](<WhatsApp Image 2026-11-29 at 6.30.28 PM.jpeg>)

## Configuration (K = 1)

`config.py` is set to the actual roll number:

```python
ROLL_NUMBER = "2501420001"
K = 1   # last two digits of 2501420001
```

Box parameters derived from K = 1:

| Property | Value |
|---|---|
| K mod 3 | 1 → line-numbered error diagnostics (assembler feature) |
| Starting row | 1 |
| Height | 20 rows |
| Width | 32 pixels — 16 × ((1 mod 4) + 1) = 16 × 2 |
| Starting screen address | 16416 — SCREEN + 32 × 1 |

## Quick start

### 1. Run the Python Assembler (Part B)
```bash
cd capstone/PART-B
python assembler.py add.asm add.hack
python assembler.py Max.asm Max.hack
python assembler.py Rect.asm Rect.hack
python assembler.py pong.asm pong.hack
python assembler.py ../PART-C/Box.asm ../PART-C/Box.hack
```

### 2. Test Hardware Simulator (Part A)
Load and run the official test scripts (`CPU.tst`, `Memory.tst`, `ComputerAdd.tst`, `ComputerMax.tst`, `ComputerRect.tst`) with the respective chips in `capstone/PART-A/`:
- `CPU.hdl`
- `Memory.hdl`
- `Computer.hdl`

### 3. Run Box in CPU Emulator (Part C)
1. Open the Nand2Tetris **CPU Emulator**.
2. Load `capstone/PART-C/Box.hack`.
3. Set speed to Fast / No display animation.
4. Press Run (`>>`).
5. Hold any key in the keyboard window to display the 32×20 black box starting at row 1. Release to clear.
