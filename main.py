"""Write the upgraded fried rice recipe to /output/entry.txt (program/v1).

The recipe is a fixed string: the program is deterministic, so every run
writes byte-identical output.
"""

import os

RECIPE = """MISO BROWN-BUTTER FRIED RICE, from 2 cups (300g) day-old rice.

SAUCE: 1 tbsp white miso, 1 tbsp soy sauce, 1 tsp sesame oil, 1 tsp chilli crisp, 1 tsp honey.
NEED: 2 eggs, beaten; 100g chicken, diced; 80g peas; 1 carrot, diced; 3 garlic cloves + 1 tbsp ginger, minced; 2 spring onions; 1 tbsp butter; 1 lime wedge.

1. Wok on HIGH till smoking, 1 tbsp oil. Fry chicken 3 min till golden; set aside.
2. Brown butter 1 min; add garlic, ginger, 30 sec. Scramble eggs 30 sec; push aside.
3. Add rice, peas, carrot. Press flat, leave 90 sec to crust, then toss.
4. Sauce round the hot edges, toss 1 min. Return chicken, spring onions; lime juice over. Serve at once.

VARIATIONS: (1) Kimchi: swap peas for 80g kimchi + 1 tsp gochujang. (2) Pineapple-cashew: swap chicken for 100g pineapple + 40g cashews, skip honey.

TIPS (separate, smoky, never soggy): (1) Cold day-old rice only; warm rice clumps. (2) Wok screaming hot; don't crowd it. (3) Sauce on the hot edge, never the rice, no lid."""


def write_entry(text, path="/output/entry.txt"):
    """Write *text* as UTF-8 to *path*, creating the directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(RECIPE)


if __name__ == "__main__":
    main()
