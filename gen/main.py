"""Prints digests that Python's hashlib makes.

A line has the size of the data, the four digests of SHA-3, and 200 bytes of
SHAKE128 and of SHAKE256.
"""

import hashlib


def data(size):
    return bytes((at * 7 + size) % 256 for at in range(size))


for size in [*range(0, 340, 1), 1000, 4096, 10007]:
    out = [hashlib.new(kind, data(size)).hexdigest() for kind in ("sha3_224", "sha3_256", "sha3_384", "sha3_512")]
    out += [hashlib.new(kind, data(size)).hexdigest(200) for kind in ("shake_128", "shake_256")]
    print(size, *out)
