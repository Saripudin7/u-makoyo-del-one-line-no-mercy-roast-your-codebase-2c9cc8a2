"""One Line, No Mercy: Roast Your Codebase.

Writes a single original roast line about a messy codebase to the
entry file. The line names specific, recognizable flaws: a README that
has promised "coming soon" for years, a TODO list that dwarfs the test
suite, and a shipping record of nothing but excuses.
"""

import os

ROAST = (
    "Your README has promised 'coming soon' since 2019, "
    "your TODOs outnumber your tests 47 to 0, "
    "and the only thing you ever shipped on schedule was your excuses"
)


def main() -> None:
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ROAST)
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
