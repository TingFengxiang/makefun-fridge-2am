"""Write the submission for The 2 AM Fridge Excuse."""

from pathlib import Path


ENTRY_PATH = Path("/output/entry.txt")
EXCUSE = "I hid the snacks from your 2 AM self. You're welcome, traitor."


def format_entry(message: str) -> str:
    """Keep exactly one final line feed, even for preformatted text."""
    return message.rstrip("\r\n") + "\n"


def write_entry(destination: Path, text: str) -> None:
    """Save UTF-8 bytes without platform-specific newline translation."""
    payload = text.encode("utf-8")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(payload)


def main() -> None:
    """Save the fridge's reply and echo it to the console."""
    text = format_entry(EXCUSE)
    write_entry(ENTRY_PATH, text)
    print(text, end="")


if __name__ == "__main__":
    main()
