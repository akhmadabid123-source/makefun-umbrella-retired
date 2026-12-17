"""Retired Mid-Rain — one-line umbrella entry."""

from pathlib import Path

# Character cap for this bounty; the entry below sits inside it.
LIMIT = 280
TEXT = (
    "I didn't vanish, I retired mid-rain: you opened me against a 40 km/h gust, "
    "bent two ribs, then left me dripping in a taxi - even umbrellas draw the "
    "line at being both parachute and lost property."
)


def emit() -> None:
    if not 1 <= len(TEXT) <= LIMIT:
        raise ValueError(len(TEXT))
    if "\n" in TEXT:
        raise ValueError("entry must stay one line")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    emit()
