#!/usr/bin/env python3
"""Two-pass assembler for the 16-bit Hack computer (Nand2Tetris)."""

from __future__ import annotations

import argparse
import re
import sys
import warnings
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

try:
    from config import K as CONFIG_K
except ImportError:  # Allows importing this file from a different working directory.
    CONFIG_K = 0


PREDEFINED: Dict[str, int] = {
    "SP": 0, "LCL": 1, "ARG": 2, "THIS": 3, "THAT": 4,
    "SCREEN": 16384, "KBD": 24576,
}
PREDEFINED.update({f"R{i}": i for i in range(16)})

COMP: Dict[str, str] = {
    "0": "0101010", "1": "0111111", "-1": "0111010",
    "D": "0001100", "A": "0110000", "M": "1110000",
    "!D": "0001101", "!A": "0110001", "!M": "1110001",
    "-D": "0001111", "-A": "0110011", "-M": "1110011",
    "D+1": "0011111", "A+1": "0110111", "M+1": "1110111",
    "D-1": "0001110", "A-1": "0110010", "M-1": "1110010",
    "D+A": "0000010", "D+M": "1000010",
    "D-A": "0010011", "D-M": "1010011",
    "A-D": "0000111", "M-D": "1000111",
    "D&A": "0000000", "D&M": "1000000",
    "D|A": "0010101", "D|M": "1010101",
}
DEST_BITS = {"A": "100", "D": "010", "M": "001"}
JUMP_BITS = {
    "": "000", "JGT": "001", "JEQ": "010", "JGE": "011",
    "JLT": "100", "JNE": "101", "JLE": "110", "JMP": "111",
}
SYMBOL_RE = re.compile(r"^[A-Za-z_.$:][A-Za-z0-9_.$:]*$")


class AssemblerError(Exception):
    """An assembly error carrying the original source line number."""

    def __init__(self, line_number: int, message: str):
        self.line_number = line_number
        self.message = message
        super().__init__(f"Line {line_number}: {message}")


def clean_source(source: str) -> List[Tuple[int, str]]:
    """Remove comments/blank lines while preserving original line numbers."""
    cleaned: List[Tuple[int, str]] = []
    for line_number, raw_line in enumerate(source.splitlines(), start=1):
        line = raw_line.split("//", 1)[0].strip()
        if line:
            cleaned.append((line_number, re.sub(r"\s+", "", line)))
    return cleaned


def _valid_symbol(symbol: str) -> bool:
    return bool(SYMBOL_RE.fullmatch(symbol))


def _parse_a_value(value: str, symbols: Dict[str, int], next_variable: List[int], line_number: int) -> int:
    if not value:
        raise AssemblerError(line_number, "missing value after '@'")
    if value.isdecimal():
        address = int(value, 10)
    else:
        if not _valid_symbol(value):
            raise AssemblerError(line_number, f"invalid A-instruction symbol '{value}'")
        if value not in symbols:
            address = next_variable[0]
            if address > 32767:
                raise AssemblerError(line_number, "variable address exceeds the Hack address range")
            symbols[value] = address
            next_variable[0] += 1
        else:
            address = symbols[value]
    if not 0 <= address <= 32767:
        raise AssemblerError(line_number, f"A-instruction value {address} is outside 0..32767")
    return address


def _encode_c_instruction(instruction: str, line_number: int) -> str:
    if instruction.count("=") > 1 or instruction.count(";") > 1:
        raise AssemblerError(line_number, f"invalid C-instruction '{instruction}'")

    if ";" in instruction:
        left, jump = instruction.split(";", 1)
    else:
        left, jump = instruction, ""

    if "=" in left:
        dest, comp = left.split("=", 1)
    else:
        dest, comp = "", left

    if not comp or comp not in COMP:
        raise AssemblerError(line_number, f"unknown comp field in '{instruction}'")
    if jump not in JUMP_BITS:
        raise AssemblerError(line_number, f"unknown jump field in '{instruction}'")
    if any(char not in DEST_BITS for char in dest) or len(set(dest)) != len(dest):
        raise AssemblerError(line_number, f"invalid destination field in '{instruction}'")

    dest_bits = "".join("1" if register in dest else "0" for register in "ADM")
    return "111" + COMP[comp] + dest_bits + JUMP_BITS[jump]


def assemble_text(source: str, k: int = 0) -> Tuple[List[str], Dict[str, int], Dict[str, str]]:
    """Assemble source and return (machine_code, all_symbols, user_symbols)."""
    lines = clean_source(source)
    symbols = dict(PREDEFINED)
    user_symbols: Dict[str, str] = {}
    instructions: List[Tuple[int, str]] = []
    duplicate_labels: List[Tuple[int, str]] = []

    # Pass 1: collect label declarations and ROM addresses.
    rom_address = 0
    for line_number, line in lines:
        if line.startswith("("):
            if not line.endswith(")") or len(line) < 3:
                raise AssemblerError(line_number, f"malformed label declaration '{line}'")
            label = line[1:-1]
            if not _valid_symbol(label):
                raise AssemblerError(line_number, f"invalid label name '{label}'")
            if label in symbols:
                if label in user_symbols and k % 3 == 2:
                    duplicate_labels.append((line_number, label))
                    warnings.warn(
                        f"Line {line_number}: duplicate label '{label}'; keeping the first declaration.",
                        RuntimeWarning,
                        stacklevel=2,
                    )
                    continue  # Keep the first declaration's address.
                raise AssemblerError(line_number, f"duplicate or reserved label '{label}'")
            symbols[label] = rom_address
            user_symbols[label] = "label"
        else:
            if line.startswith("(") or line.endswith(")"):
                raise AssemblerError(line_number, f"malformed label declaration '{line}'")
            instructions.append((line_number, line))
            rom_address += 1

    # Pass 2: translate A- and C-instructions, allocating variables from RAM[16].
    machine_code: List[str] = []
    next_variable = [16]
    for line_number, instruction in instructions:
        if instruction.startswith("@"):
            address = _parse_a_value(instruction[1:], symbols, next_variable, line_number)
            machine_code.append(f"{address:016b}")
            operand = instruction[1:]
            if not operand.isdecimal() and operand not in PREDEFINED and operand not in user_symbols:
                user_symbols[operand] = "variable"
        else:
            machine_code.append(_encode_c_instruction(instruction, line_number))

    # Add only variables actually allocated in this assembly to the user symbol table.
    # The order of insertion follows their first use in the source program.
    return machine_code, symbols, user_symbols


def write_symbols(path: Path, symbols: Dict[str, int], user_symbols: Dict[str, str]) -> None:
    """Write predefined symbols plus all source labels and allocated variables."""
    lines = ["SYMBOL\tADDRESS\tTYPE"]
    for name in PREDEFINED:
        lines.append(f"{name}\t{symbols[name]}\tpredefined")
    for name, kind in user_symbols.items():
        if name in symbols:
            lines.append(f"{name}\t{symbols[name]}\t{kind}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def assemble_file(input_path: Path, k: int) -> Path:
    try:
        source = input_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise AssemblerError(0, f"cannot read '{input_path}': {exc}") from exc

    machine_code, symbols, user_symbols = assemble_text(source, k=k)
    output_path = input_path.with_suffix(".hack")
    output_path.write_text("\n".join(machine_code) + "\n", encoding="utf-8")

    if k % 3 == 0:
        write_symbols(input_path.with_name("symbols.txt"), symbols, user_symbols)

    return output_path


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Assemble a Hack .asm file into a .hack file.")
    parser.add_argument("input", type=Path, help="input .asm file")
    parser.add_argument("--k", type=int, default=CONFIG_K,
                        help="last two digits of your roll number (default: config.py)")
    args = parser.parse_args(argv)

    if not 0 <= args.k <= 99:
        parser.error("K must be between 0 and 99 (the last two digits of the roll number).")
    if args.input.suffix.lower() != ".asm":
        parser.error("input file must have a .asm extension")

    try:
        output_path = assemble_file(args.input, args.k)
    except AssemblerError as exc:
        print(str(exc) if exc.line_number else exc.message, file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"File error: {exc}", file=sys.stderr)
        return 1

    print(f"Assembled {args.input} -> {output_path}")
    print(f"K = {args.k}; K mod 3 = {args.k % 3}")
    if args.k % 3 == 0:
        print("Extra feature: symbols.txt generated.")
    elif args.k % 3 == 1:
        print("Extra feature: line-numbered error diagnostics enabled.")
    else:
        print("Extra feature: duplicate-label warnings enabled.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
