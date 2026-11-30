"""Defend Your Weirdest Food Combo in One Line.

Writes a single original one-line defense of a weird food pairing to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output, then ./output).
The line is 1-199 characters, one sentence, no trailing newline.
"""

import os

MAX_CHARS = 199

DEFENSE = (
    "A dill pickle belongs on a peanut butter sandwich because its cold, "
    "vinegary crunch is the only thing sharp enough to cut through the "
    "sticky sweetness \u2014 a lifeguard diving into peanut butter."
)


def resolve_output_dir() -> str:
    """Pick the output directory: env var first, then /output, then ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return "./output"


def validate(line: str) -> None:
    """Enforce the competition gate: 1-199 chars, non-blank, single line."""
    if not line or not line.strip():
        raise ValueError("defense must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("defense must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("defense must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"defense is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    # One sentence: exactly one sentence-ending period, at the very end.
    if line.count(". ") > 0 or not line.endswith("."):
        raise ValueError("defense must be exactly one sentence")


def main() -> None:
    validate(DEFENSE)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(DEFENSE)
    print(f"Wrote {len(DEFENSE)} characters to {path}")


if __name__ == "__main__":
    main()
