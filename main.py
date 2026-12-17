"""One-line entry: Retired Mid-Rain."""

import os

ENTRY = (
    "I didn't vanish, I retired mid-rain: you opened me against a 40 km/h gust, bent two ribs, then left me dripping in a taxi - even umbrellas draw the line at being both parachute and lost property."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY, "entry must stay one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
