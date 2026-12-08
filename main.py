"""Deterministic entrypoint for One Sentence to Grow AgentQuest."""

from pathlib import Path
import sys

# Initial Round-1 working baseline (to be replaced after pairwise judge optimization).
PITCH = (
    "Let two AgentQuest profiles link a shared daily check-in streak that "
    "unlocks a joint badge after seven days together, so partners remind each "
    "other to return each day and every milestone mints two badges instead of one."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 240


def validate_pitch(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("Pitch must not be empty or whitespace only.")
    if "\n" in text or "\r" in text:
        raise ValueError("Pitch must be a single line without line breaks.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Pitch exceeds {MAX_CHARS} characters: {len(text)}")
    return text


def main() -> int:
    output = validate_pitch(PITCH)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(output.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
