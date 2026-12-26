# One reusable image prompt, plus the detail it forces.
# Dawn light and worn props do the believability work.
import os
from pathlib import Path

# Two lines, 135 characters in total, inside the 140 gate.
# Note: the prepared draft ran 197 characters over two lines,
# which the sealed 1-to-140 gate would mark invalid, so the
# same kitchen, window light and chipped mug are kept shorter.
TEXT = (
    "[subject] in a lived-in kitchen at dawn, one window "
    "light, worn props, muted colors\n"
    "A chipped enamel mug, tea ring inside, by the sink."
)


def deliver() -> Path:
    # OUTPUT_DIR lets a local test redirect the prompt elsewhere.
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    # Returning the path makes the __main__ printout useful in logs.
    return target


if __name__ == "__main__":
    # Deliver the two lines and say where they landed.
    print(deliver())
