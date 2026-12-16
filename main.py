#!/usr/bin/env python3
"""Save the Oversalted Soup entry writer.

Writes the final recipe entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output) and verifies it by reading it back.
"""

import os

ENTRY = """For a 3-litre pot:
1. Ladle 1 litre of soup into a jug; cool, then freeze it as salty stock—nothing wasted.
2. Add 1 litre hot water, 250g potato in 1cm cubes, and 150g carrot in 5mm coins. Simmer uncovered 12 minutes, stirring twice.
3. Mash a few potato pieces against the side; stir in 1 tablespoon olive oil, 2 teaspoons lemon juice, and 1 teaspoon sugar.
4. Taste. If still sharp, add 250ml hot water; simmer 2 minutes more.
5. Rest 2 minutes; serve with unsalted bread, inside 20 minutes.
Why: dilution cuts salt in every spoonful by about a third, while potato restores body and acid and fat soften the rest."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    with open(output_path, "r", encoding="utf-8") as handle:
        written = handle.read()

    assert written == ENTRY, "entry.txt does not match the intended entry"
    assert 1 <= len(written) <= 780, f"entry length out of range: {len(written)}"
    assert len(written.split()) <= 120, f"entry has too many words: {len(written.split())}"

    # Structural guard: the recipe must keep its five numbered steps in
    # order and its closing explanation, so a future edit cannot silently
    # drop a step while still passing the length checks above.
    lines = written.splitlines()
    numbered = [line for line in lines if line[:2] in {"1.", "2.", "3.", "4.", "5."}]
    assert [line[0] for line in numbered] == ["1", "2", "3", "4", "5"], (
        "entry must contain numbered steps 1 to 5 in order"
    )
    assert lines[-1].startswith("Why:"), "entry must end with the Why explanation"


if __name__ == "__main__":
    main()
