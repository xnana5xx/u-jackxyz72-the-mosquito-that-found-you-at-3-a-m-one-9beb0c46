"""Write the mosquito's one-line alibi to /output/entry.txt.

The line is fixed on purpose: the same confession, byte for byte,
every time the program runs. No network, no clock, no dice — the
mosquito has already decided what it is going to say.
"""

import os

ALIBI = (
    "3:07 a.m. I waited behind the laundry chair for the ankle "
    "you kicked out of the blanket. Worth it."
)


def main() -> None:
    # The gate allows at most 100 characters; refuse to write an
    # over-long alibi rather than quietly producing an invalid entry.
    if not 1 <= len(ALIBI) <= 100:
        raise ValueError(f"alibi is {len(ALIBI)} characters, cap is 100")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ALIBI)


if __name__ == "__main__":
    main()
