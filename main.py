"""Write one excuse for sleeping through an alarm to /output/entry.txt."""

from pathlib import Path

# Three alarms is the believable detail; the union is the blame-shift,
# and every one of them calling in sick is the payoff.
LINE = (
    "Sorry, my three alarms unionized, agreed one would wake me, "
    "then all three called in sick."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 140, len(text)
    assert text and "\n" not in text
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
