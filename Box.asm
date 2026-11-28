// Box.asm   K = 97
// Box: starts at row 97, 20 rows tall, 16*((97 mod 4)+1) = 32 pixels wide (2 words)
// Start address = SCREEN + 32*97 = 16384 + 3104 = 19488
// While any key is pressed -> black box; key released -> white (box disappears)

(LOOP)
    @KBD
    D=M
    @BLACK
    D;JNE          // key pressed -> go black
    @color
    M=0            // no key -> white
    @DRAW
    0;JMP
(BLACK)
    @color
    M=-1           // all 16 bits = 1 -> black pixels

(DRAW)
    @19488
    D=A
    @addr
    M=D            // addr = start of first row of the box
    @20
    D=A
    @rows
    M=D            // rows = 20 rows left to draw

(ROW)
    @color
    D=M
    @addr
    A=M
    M=D            // left word (16 px)
    A=A+1
    M=D            // right word (next 16 px)
    @32
    D=A
    @addr
    M=D+M          // move down one screen row (32 words)
    @rows
    M=M-1
    D=M
    @ROW
    D;JGT          // more rows left?
    @LOOP
    0;JMP          // start again: re-read keyboard
