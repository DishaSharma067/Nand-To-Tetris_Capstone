#!/usr/bin/env python3
"""Hack assembler: .asm -> .hack   Usage: python assembler.py Prog.asm"""
import sys, os

K = 97                # last two digits of roll no. 2501010197
# K mod 3 = 1  ->  extra feature: clear error message with line number (no crash)

COMP = {
    '0':'0101010','1':'0111111','-1':'0111010','D':'0001100','A':'0110000',
    '!D':'0001101','!A':'0110001','-D':'0001111','-A':'0110011',
    'D+1':'0011111','A+1':'0110111','D-1':'0001110','A-1':'0110010',
    'D+A':'0000010','D-A':'0010011','A-D':'0000111','D&A':'0000000','D|A':'0010101',
    'M':'1110000','!M':'1110001','-M':'1110011','M+1':'1110111','M-1':'1110010',
    'D+M':'1000010','D-M':'1010011','M-D':'1000111','D&M':'1000000','D|M':'1010101',
}
DEST = {'':'000','M':'001','D':'010','MD':'011','A':'100','AM':'101','AD':'110','AMD':'111'}
JUMP = {'':'000','JGT':'001','JEQ':'010','JGE':'011','JLT':'100','JNE':'101','JLE':'110','JMP':'111'}

def predefined():
    t = {'SP':0,'LCL':1,'ARG':2,'THIS':3,'THAT':4,'SCREEN':16384,'KBD':24576}
    for i in range(16):
        t['R%d' % i] = i
    return t

def clean(line):
    return line.split('//')[0].strip().replace(' ', '')

def first_pass(lines):
    """Remove comments/blank lines, record label addresses."""
    symbols, prog = predefined(), []
    for n, raw in enumerate(lines, 1):
        s = clean(raw)
        if not s:
            continue
        if s.startswith('(') and s.endswith(')'):
            symbols[s[1:-1]] = len(prog)
        else:
            prog.append((n, s))
    return symbols, prog

def encode_c(s):
    dest, comp, jump = '', s, ''
    if '=' in s:
        dest, comp = s.split('=', 1)
    if ';' in comp:
        comp, jump = comp.split(';', 1)
    if comp not in COMP or dest not in DEST or jump not in JUMP:
        raise ValueError('invalid instruction')
    return '111' + COMP[comp] + DEST[dest] + JUMP[jump]

def second_pass(prog, symbols):
    out, errors, next_var = [], [], 16
    for n, s in prog:
        try:
            if s.startswith('@'):
                sym = s[1:]
                if not sym:
                    raise ValueError('empty A-instruction')
                if sym.isdigit():
                    val = int(sym)
                else:
                    if not (sym[0].isalpha() or sym[0] in '_.$:'):
                        raise ValueError('invalid symbol name')
                    if sym not in symbols:
                        symbols[sym] = next_var
                        next_var += 1
                    val = symbols[sym]
                if val > 32767:
                    raise ValueError('address out of range')
                out.append(format(val, '016b'))
            else:
                out.append(encode_c(s))
        except ValueError as e:
            errors.append('Line %d: %s' % (n, e))   # extra feature: report and keep going
    return out, errors

def main():
    if len(sys.argv) != 2:
        sys.exit('Usage: python assembler.py File.asm')
    path = sys.argv[1]
    with open(path) as f:
        lines = f.read().splitlines()
    symbols, prog = first_pass(lines)
    out, errors = second_pass(prog, symbols)
    if errors:
        for e in errors:
            print(e)
        sys.exit(1)
    hack = os.path.splitext(path)[0] + '.hack'
    with open(hack, 'w') as f:
        f.write('\n'.join(out) + '\n')
    print('Wrote', hack)

if __name__ == '__main__':
    main()
