import os
from operator import mul

_TO_BYTE = (
    b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"",
    b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"",
    b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"",
    b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"",
    b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"",
    b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"", b"",
    b"",
    b"a", b"b", b"c", b"d", b"e", b"f", b"g", b"h", b"i", b"j", b"k", b"l", b"m",
    b"n", b"o", b"p", b"q", b"r", b"s", b"t", b"u", b"v", b"w", b"x", b"y", b"z",
).__getitem__
_ALPHA_TO_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz\n", b" " * 27)
_DIGITS_NL = b"0123456789\n"


def decode(data: bytes) -> bytes:
    letters = map(_TO_BYTE, data.translate(None, _DIGITS_NL))
    counts = map(int, data.translate(_ALPHA_TO_SPACE).split())
    return b"".join(map(mul, letters, counts))


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(f"{in_dir}/{name}", "rb", buffering=0) as f:
        data = f.read()
    out_name = f"{name[:-3]}.out" if name.endswith(".in") else f"{name}.out"
    with open(f"{out_dir}/{out_name}", "wb", buffering=0) as f:
        f.write(decode(data))
        f.write(b"\n")


if __name__ == "__main__":
    main()
