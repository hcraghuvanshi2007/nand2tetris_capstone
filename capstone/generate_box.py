#!/usr/bin/env python3
"""Generate the personalized Box.asm program from roll-number value K."""

from __future__ import annotations

import argparse
from pathlib import Path

try:
    from config import K as CONFIG_K
except ImportError:
    CONFIG_K = 0


def build_box_assembly(k: int) -> str:
    if not 0 <= k <= 99:
        raise ValueError("K must be between 0 and 99.")

    width_words = (k % 4) + 1
    first_screen_address = 16384 + 32 * k

    return f"""// Nand2Tetris Capstone: Make the Computer Draw a Box
// PERSONALIZATION PLACEHOLDER/CONFIGURATION: K = {k:02d}
// Starting row = K = {k}; height = 20 rows
// Width = 16 * ((K mod 4) + 1) = {width_words * 16} pixels ({width_words} screen word(s))
// The box begins at the left edge. Any pressed key draws it; no key erases it.

(LOOP)
    @KBD
    D=M
    @DRAW
    D;JNE
    @ERASE
    0;JMP

(DRAW)
    @FILL_VALUE
    M=-1
    @RENDER
    0;JMP

(ERASE)
    @FILL_VALUE
    M=0

(RENDER)
    // Address of the first word in row K.
    @{first_screen_address}
    D=A
    @ROW_ADDR
    M=D

    // Repeat for the 20 rows of the box.
    @20
    D=A
    @ROWS_LEFT
    M=D

(ROW_LOOP)
    // Reset the number of words to draw in this row.
    @{width_words}
    D=A
    @WORDS_LEFT
    M=D

    @ROW_ADDR
    D=M
    @PTR
    M=D

(WORD_LOOP)
    // Write either all black pixels (-1) or all white pixels (0).
    @FILL_VALUE
    D=M
    @PTR
    A=M
    M=D

    // Advance to the next 16-pixel word in this row.
    @PTR
    M=M+1
    @WORDS_LEFT
    MD=M-1
    @WORD_LOOP
    D;JGT

    // The next screen row begins 32 words after the current row.
    @32
    D=A
    @ROW_ADDR
    M=D+M

    @ROWS_LEFT
    MD=M-1
    @ROW_LOOP
    D;JGT

    @LOOP
    0;JMP
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Box.asm for your personal K value.")
    parser.add_argument("--k", type=int, default=CONFIG_K,
                        help="last two digits of your roll number (default: config.py)")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("Box.asm"),
                        help="output assembly path (default: this folder/Box.asm)")
    args = parser.parse_args()

    try:
        assembly = build_box_assembly(args.k)
        args.output.write_text(assembly, encoding="utf-8")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))

    width_words = (args.k % 4) + 1
    print(f"Generated {args.output}")
    print(f"K={args.k}, start row={args.k}, height=20, width={16 * width_words} pixels")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
