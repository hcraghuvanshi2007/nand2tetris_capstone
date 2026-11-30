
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
