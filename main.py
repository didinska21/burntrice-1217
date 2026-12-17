"""Save the burnt rice: three steps, written to the entry file."""

from pathlib import Path

# Stop the cooking first, then separate, then deodorise.
FIRST_STEP = (
    "1) Off heat: stand pot in 2 cm cold water, lid on, 2 minutes; "
    "never stir. "
)
REST = (
    "2) Spoon top rice into a warm wide bowl, stopping 1 cm above "
    "the scorch — leave that buffer behind. "
    "3) Cover with a damp towel 5 minutes to absorb smoke, then "
    "fluff with a spoon so grains stay separate."
)


def entry() -> str:
    """Return the three-step rescue (276 characters)."""
    return FIRST_STEP + REST


def main() -> None:
    """Write the entry to /output/entry.txt, no trailing newline."""
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
