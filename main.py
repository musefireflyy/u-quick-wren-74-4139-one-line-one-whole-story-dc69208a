"""One Line, One Whole Story — a tiny story with a character, a turn, and an ending that lands.

The keeper tends the lamp for forty years; on his last night the turn arrives:
the ships were never coming for him, only for the light.
"""

import os

STORY = "Every night for forty years the lighthouse keeper lit the lamp; on his last night he understood the ships had never been coming for him — only for the light."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()

# The keeper's lamp stays lit: forty years of tending, one night of seeing clearly.
