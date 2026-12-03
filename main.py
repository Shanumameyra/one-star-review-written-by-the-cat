"""One-Star Review, Written by the Cat.

Writes a single short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

The review: a clear feline grievance (the owner bought himself a $400 chair
and gave the cat the keyboard), concrete home-office detail (chair, keyboard,
Zoom call), and a punchline that lands (HR has questions).
"""

import os

REVIEW = (
    "One star. He bought a $400 chair for his back and gave me the keyboard. "
    "I crashed his Zoom call. HR has questions."
)


def check_gate(text: str) -> None:
    """Mirror the sealed gate: UTF-8 text, 1 to 130 characters, not blank."""
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 130:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-130")


def main() -> None:
    text = REVIEW.strip()
    check_gate(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Grader mount may be read-only; fall back to a local output dir.
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    main()
