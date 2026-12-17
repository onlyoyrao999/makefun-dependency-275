#!/usr/bin/env python3
"""Just One More Dependency — one-line entry for make.fun."""
import os

TEXT = (
    "I only need left-pad to add four spaces — its 47 transitive "
    "dependencies are just the entourage that carries the spaces in."
)


def validate(text: str) -> str:
    """Return the stripped entry, enforcing the 1-200 character limit."""
    cleaned = " ".join(text.split())
    assert cleaned, "entry must not be empty"
    assert "\n" not in cleaned, "entry must be a single line"
    assert 1 <= len(cleaned) <= 200, f"entry is {len(cleaned)} chars, limit is 200"
    return cleaned


def main() -> None:
    entry = validate(TEXT)
    assert entry == TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(f"({len(TEXT)} chars)")


if __name__ == "__main__":
    main()
