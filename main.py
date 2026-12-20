"""Write the one-line alarm clock review entry to /output/entry.txt."""
import os

LINE = "Pros: glow soft enough for 3 a.m. Cons: at 6:30 it screams like I owe it money. Would buy again."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(out)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
