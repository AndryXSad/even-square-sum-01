"""Sum the squares of the even integers on one line, exactly.

The grader hands each case as the only file in the input directory
(MAKEFUN_INPUT_DIR, default /input) and takes the answer from the output
directory (MAKEFUN_OUTPUT_DIR, default /output) under the same stem with
a .out suffix. Integers may run to 1,000 digits, so parity is read from
the last digit before any conversion, odd values are never converted,
and even values go through Python's exact integers. Squares of long
repeated tokens are cached.
"""

import os
import sys


def even_square_sum(data):
    total = 0
    cache = {}
    cache_get = cache.get
    to_int = int
    for token in data.split():
        # Last byte is the final decimal digit; ASCII digits start at
        # 48, so the byte's low bit is the digit's own parity.
        if token[-1] & 1:
            continue
        if len(token) > 18:
            square = cache_get(token)
            if square is None:
                value = to_int(token)
                square = value * value
                cache[token] = square
            total += square
        else:
            value = to_int(token)
            total += value * value
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        names = sorted(os.listdir(input_dir))
    except OSError:
        names = []
    inputs = [name for name in names if name.endswith(".in")]
    if not inputs:
        # No case file mounted: fall back to standard input/output.
        data = sys.stdin.buffer.read()
        sys.stdout.write(str(even_square_sum(data)) + "\n")
        return
    os.makedirs(output_dir, exist_ok=True)
    for name in inputs:
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = str(even_square_sum(data)) + "\n"
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "w") as handle:
            handle.write(answer)


if __name__ == "__main__":
    main()
