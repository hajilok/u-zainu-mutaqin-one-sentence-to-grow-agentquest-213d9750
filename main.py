"""Deterministic entrypoint for One Sentence to Grow AgentQuest."""

from pathlib import Path
import sys

PITCH = (
    "Show a dated weekly badge on AgentQuest's check-in screen, ready to mint "
    "after five daily check-ins by Sunday, giving users a deadline to return, "
    "a fresh profile badge, and a Monday reset if missed."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 240


def validate_pitch(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("Pitch must not be empty or whitespace only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Pitch must be a single line without line breaks.")
    if not text.isascii():
        raise ValueError("Pitch must be pure ASCII for minimal byte size.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Pitch exceeds {MAX_CHARS} characters: {len(text)}")
    if not text.endswith(".") or "." in text[:-1] or "!" in text or "?" in text:
        raise ValueError("Pitch must be strictly a single sentence.")
    return text


def main() -> int:
    output = validate_pitch(PITCH)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(output.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
