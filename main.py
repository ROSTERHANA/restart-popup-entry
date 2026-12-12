"""Entry for the honest one-line update popup bounty.

Writes the single entry line to /output/entry.txt (MAKEFUN_OUTPUT_DIR
stands in for /output outside the grader, as in the game kit's starter).
Standard library only, no network, deterministic output.
The entry line is kept on one line, well under the length cap.
"""

import os

ENTRY = "Please restart. This update fixes the bug we introduced in the last update."


def main() -> None:
    assert "\n" not in ENTRY and len(ENTRY) <= 120
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
