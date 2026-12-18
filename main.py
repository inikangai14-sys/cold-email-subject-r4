"""Write the cold-email subject-line formula entry to entry.txt."""

import os

TEXT = (
    "Formula: [Name], [counted flaw] on [page] — I drafted the fix, send it? "
    "Example: Maya, 3 broken checkout links on your pricing page — I drafted the fix, send it?"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
