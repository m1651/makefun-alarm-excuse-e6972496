"""Write one funny alarm-clock excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry, I hit snooze on myself: after yesterday's flight across "
    "the room, my 7 A.M. beep is still on workers' comp."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
