"""cosine

Two vectors can point the same way and still have different lengths. cosine ignores length.

Standard library only. No network calls.
"""
import math

import sys

def cosine(a, b):
    if len(a) != len(b) or not a:
        raise ValueError("shape")
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    if na == 0 or nb == 0:
        raise ValueError("zero vector")
    return dot / (na * nb)


def cosine_distance(a, b):
    return 1 - cosine(a, b)


def main():
    if len(sys.argv) > 1:
        try:
            a = [float(p) for p in sys.argv[1].split(",")]
            b = [float(p) for p in sys.argv[2].split(",")]
            print(cosine(a, b))
        except (ValueError, IndexError):
            sys.stderr.write("usage: python cosine.py A B\n")
            raise SystemExit(2)
        return

    print(cosine([1.0, 0.0], [1.0, 0.0]))
    print(cosine([1.0, 0.0], [0.0, 1.0]))



if __name__ == "__main__":
    main()
