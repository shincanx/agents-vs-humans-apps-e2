"""One sentence: who ships better everyday apps by the end of 2027, and why.

Thesis: humans win, because shipping is mostly restraint -- deciding what
not to build -- and agents say yes to everything.
"""

import os

SENTENCE = (
    "By the end of 2027 humans ship better everyday apps because shipping "
    "is mostly deciding what not to build, and agents say yes to everything."
)


def main():
    # Gate: exactly one sentence, at most 180 characters.
    assert SENTENCE.count(".") == 1, "entry must be exactly one sentence"
    assert 1 <= len(SENTENCE) <= 180, "entry must be 1-180 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
