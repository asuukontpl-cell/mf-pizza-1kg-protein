"""make.fun entry: a one-text pitch for a 1 kg high-protein pizza.

The program writes exactly one pitch to <output dir>/entry.txt and
nothing else. The pitch is a fixed string: deterministic by design, no
network, no randomness, no input read. The output directory is
$MAKEFUN_OUTPUT_DIR, falling back to /output (the grader's container).

The pitch: concrete protein amounts for a whole kilo of pizza, a crust
worth craving, written for an ordinary home cook.
"""

import os

TEXT = "One kilo of pizza, 120 grams of protein, zero compromise: a 500 g dough of bread flour, water, yeast and salt, stretched thin and baked at 250°C until the crust blisters. The base is 300 g Greek yoghurt blended with garlic and lemon, the cheese 200 g low-fat mozzarella, the topping 250 g grilled chicken breast, 100 g turkey ham and a handful of spinach. Every slice carries 30 g of protein and still tastes like Friday night, not a meal plan. Bake it once and your gym group will ask for the recipe before they ask for your routine."


def main() -> None:
    if not TEXT.strip():
        raise SystemExit("entry text must not be blank")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
