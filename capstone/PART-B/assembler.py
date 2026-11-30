
import re
import sys


# 1. SYMBOL TABLE


SYMBOLS = {
    "SP": 0,
    "LCL": 1,
    "ARG": 2,
    "THIS": 3,
    "THAT": 4,
    "SCREEN": 16384,
    "KBD": 24576
}

# Predefined registers R0 to R15
for i in range(16):
    SYMBOLS["R" + str(i)] = i

