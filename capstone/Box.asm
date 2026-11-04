// Nand2Tetris Capstone: Make the Computer Draw a Box
// PERSONALIZATION PLACEHOLDER/CONFIGURATION: K = 00
// Starting row = K = 0; height = 20 rows
// Width = 16 * ((K mod 4) + 1) = 16 pixels (1 screen word(s))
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
    @16384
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
    @1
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
