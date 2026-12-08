"""Deterministic entrypoint for One Sentence to Grow AgentQuest."""

from pathlib import Path
import sys

# Round-1 tournament winner (dated weekly check-in badge); awaiting Round-2/Gen-3 lock-in.
PITCH = (
    "Tie a dated weekly AgentQuest badge to five daily check-ins before Sunday "
    "night, giving users a concrete deadline to show up each day, a fresh "
    "profile badge to mint every week, and a clean reset on Monday after any "
    "missed streak."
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
