"""One-line joke entry writer.

This tiny program puts a single joke line into entry.txt inside the
output folder that Make.fun points to. There is no randomness, no
clock reading, and no network use anywhere here, so running it twice
produces the exact same file both times.
"""

import os

# The joke itself, stored as one plain string.
ENTRY = "I told my therapist I have a fear of commitment, so I ghosted her mid-sentence."


def main():
    # Pick up the output folder from the environment, or use /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly as it is, with no newline at the end.
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
