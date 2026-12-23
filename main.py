import os
import sys

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read().rstrip(b"\r\n")

if not data:
    out = b""
else:
    sample = data[:256]
    transitions = 0
    for a, b in zip(sample, sample[1:]):
        transitions += a != b
    if len(sample) > 20 and transitions < len(sample) // 8:
        import re
        out = re.sub(rb"(.)\1*", lambda m: m[0][:1] + str(len(m[0])).encode(), data)
    else:
        nums = [str(i).encode() for i in range(100)]
        buf = bytearray()
        prev = data[0]
        n = 1
        for c in data[1:]:
            if c == prev:
                n += 1
            else:
                buf.append(prev)
                buf += nums[n] if n < 100 else str(n).encode()
                prev = c
                n = 1
        buf.append(prev)
        buf += nums[n] if n < 100 else str(n).encode()
        out = bytes(buf)

os.makedirs("/output", exist_ok=True)
with open("/output/" + name[:-3] + ".out", "wb") as f:
    f.write(out + b"\n")
