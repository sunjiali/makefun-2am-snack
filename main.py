"""Write a three-ingredient 2 AM snack recipe to entry.txt."""

import os
from pathlib import Path

TITLE = "Chili-Crisp Peanut Midnight Noodles"
INGREDIENTS = (
    "1 pack instant ramen noodles (skip the seasoning packet)",
    "2 tbsp peanut butter",
    "1 tbsp chili crisp, oil included",
)
STEPS = (
    "Boil the noodles until just springy, about 2 minutes. "
    "Save a mug of the hot cooking water, then drain.",
    "In the warm bowl, whisk the peanut butter and chili crisp "
    "with 3-4 tbsp cooking water into a glossy sauce.",
    "Toss the noodles until every strand is coated and shiny. "
    "Eat from the bowl: salty, nutty, spicy, and slick.",
)

def ingredient_line() -> str:
    return "Ingredients: " + "; ".join(INGREDIENTS) + "."

def step_lines() -> list[str]:
    return [f"{number}. {step}" for number, step in enumerate(STEPS, 1)]

def validate(text: str) -> None:
    """Check the entry fits the contest limits."""
    assert text.strip(), "entry must not be empty"
    assert len(text) <= 600, f"entry is {len(text)} characters, over 600"
    assert len(INGREDIENTS) == 3, "recipe must use exactly three ingredients"
    assert 2 <= len(STEPS) <= 3, "recipe must stay at two or three plain steps"

def build_entry() -> str:
    """Assemble the full recipe text from its fragments."""
    text = "\n".join([TITLE, ingredient_line(), *step_lines()])
    validate(text)
    return text

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry() + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
