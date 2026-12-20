"""Write the one-line alarm clock review entry to /output/entry.txt.

Review format (one line, 1-140 characters):
    Pros: <what is good>. Cons: <what is bad>. <verdict>.

The pros praise the soft glow that does not hurt at 3 a.m.; the cons
complain that the 6:30 alarm screams like a debt collector; the verdict
closes the joke by saying the reviewer would still buy it again.
"""
import os

LINE = "Pros: glow soft enough for 3 a.m. Cons: at 6:30 it screams like I owe it money. Would buy again."

MAX_LENGTH = 140


def validate(line):
    """Raise ValueError unless the review is a single 1-140 char line."""
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"review must be 1-{MAX_LENGTH} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("review must be a single line")


def main():
    """Validate the review, then write it (no trailing newline)."""
    validate(LINE)
    # Honour MAKEFUN_OUTPUT when set; default to the bounty output path.
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    return out


if __name__ == "__main__":
    main()
