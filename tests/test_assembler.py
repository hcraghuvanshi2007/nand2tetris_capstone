import sys
import unittest
from pathlib import Path

CAPSTONE_DIR = Path(__file__).resolve().parents[1] / "capstone"
sys.path.insert(0, str(CAPSTONE_DIR))

from assembler import AssemblerError, assemble_text  # noqa: E402


class AssemblerTests(unittest.TestCase):
    def test_a_and_c_instruction_encoding(self):
        code, _, _ = assemble_text("@2\nD=A\n@3\nD=D+A\n@0\nM=D\n", k=0)
        self.assertEqual(code[0], "0000000000000010")
        self.assertEqual(code[1], "1110110000010000")
        self.assertEqual(len(code), 6)

    def test_label_address_and_variable_allocation(self):
        source = """@i
M=1
(LOOP)
@i
M=M+1
@LOOP
0;JMP
"""
        code, symbols, user_symbols = assemble_text(source, k=1)
        self.assertEqual(symbols["LOOP"], 2)
        self.assertEqual(symbols["i"], 16)
        self.assertEqual(user_symbols["LOOP"], "label")
        self.assertEqual(user_symbols["i"], "variable")
        self.assertEqual(code[0], "0000000000010000")
        self.assertEqual(code[4], "0000000000000010")

    def test_invalid_instruction_has_line_number(self):
        with self.assertRaises(AssemblerError) as raised:
            assemble_text("@0\nD=INVALID\n", k=1)
        self.assertEqual(raised.exception.line_number, 2)

    def test_duplicate_label_is_rejected_unless_k_mod_3_is_two(self):
        source = "(LOOP)\n@0\n(LOOP)\n@1\n"
        with self.assertRaises(AssemblerError):
            assemble_text(source, k=0)
        code, symbols, _ = assemble_text(source, k=2)
        self.assertEqual(symbols["LOOP"], 0)
        self.assertEqual(len(code), 2)


if __name__ == "__main__":
    unittest.main()
