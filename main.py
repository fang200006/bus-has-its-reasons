"""Emit the bus's own one-sentence excuse as the entry text.

The grader runs the program twice, so the output must be byte-identical
on every run: a single fixed sentence, spoken by the bus itself.
"""

import os
from pathlib import Path
from typing import Final, Mapping

# Output contract (see the kit's RULES.txt): the grader reads
# /output/entry.txt, while local runs may redirect the directory with
# $MAKEFUN_OUTPUT_DIR. The file name itself never changes.
OUTPUT_DIR_ENV_VAR: Final = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR: Final = "/output"
ENTRY_FILENAME: Final = "entry.txt"

# Gate bounds for the entry text: UTF-8, 1 to 280 characters.
MIN_ENTRY_CHARS: Final = 1
MAX_ENTRY_CHARS: Final = 280

# The excuse: one sentence, in the bus's voice, with an everyday detail
# (the bell rung for the next stop) and the turn at the end. It is a
# fixed constant -- no randomness, clock, or input -- so both grader
# runs write byte-identical output.
EXCUSE: Final = (
    "I saw you waving, but the woman in seat three had already rung the bell "
    "for the next stop, and I disappoint my passengers strictly in the order "
    "they ask."
)


def output_path(environ: Mapping[str, str] | None = None) -> Path:
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR locally, /output in grading.

    ``environ`` is injectable so the path rule can be checked without
    mutating the process environment; by default the real one is used.
    """
    env = os.environ if environ is None else environ
    directory = env.get(OUTPUT_DIR_ENV_VAR, DEFAULT_OUTPUT_DIR)
    return Path(directory) / ENTRY_FILENAME


def validate_excuse(text: str) -> None:
    """Fail fast if the sentence ever drifts outside the gate's bounds."""
    if not MIN_ENTRY_CHARS <= len(text) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")


def render_entry(text: str) -> str:
    """The exact file contents: the sentence plus one trailing newline."""
    return text + "\n"


def write_entry(path: Path, text: str) -> None:
    """Write ``text`` to ``path`` as UTF-8 with LF newlines, creating dirs."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_entry(text), encoding="utf-8", newline="\n")


def main() -> None:
    # This sentence is 153 characters, comfortably inside the gate.
    validate_excuse(EXCUSE)
    write_entry(output_path(), EXCUSE)


if __name__ == "__main__":
    main()
