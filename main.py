"""Entry for make.fun bounty "The 3 AM Excuse".

Writes one line (under 200 characters) in the voice of a hardware
wallet refusing to sign a transaction at 3 AM, to /output/entry.txt.
Deterministic: no randomness, no network, no input. Pure standard library.
"""

import os

TEXT = "Refused. The last time I signed at 3 AM, you woke up owning a JPEG of a monkey and a lesson."

MAX_LENGTH = 200


def main() -> None:
    assert 1 <= len(TEXT) <= MAX_LENGTH, "entry must be 1-200 characters"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
