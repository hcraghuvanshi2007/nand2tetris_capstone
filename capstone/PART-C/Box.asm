
// Nand2Tetris Capstone
// Personal Number K = 1
// Starting Row = 1
// Starting Column = 0
// Height = 20 rows
// Width = 32 pixels (2 words)

// Check keyboard
(LOOP)
@KBD
D=M
@DRAW
D;JGT

// Clear box
@16416
D=A
@R13
M=D

@20
D=A
@R14
M=D

(CLEAR)
@R13
A=M
M=0

// Move to second word
@R13
M=M+1
A=M
M=0

// Move to next row
@R13
D=M
@31
D=D+A
@R13
M=D

// Decrease row counter
@R14
M=M-1
D=M
@CLEAR
D;JGT

@LOOP
0;JMP

// Draw black box
(DRAW)
@16416
D=A
@R13
M=D

@20
D=A
@R14
M=D

(DRAWLOOP)
@R13
A=M
M=-1

// Draw second word
@R13
M=M+1
A=M
M=-1

// Move to next row
@R13
D=M
@31
D=D+A
@R13
M=D

// Decrease row counter
@R14
M=M-1
D=M
@DRAWLOOP
D;JGT

@LOOP
0;JMP
