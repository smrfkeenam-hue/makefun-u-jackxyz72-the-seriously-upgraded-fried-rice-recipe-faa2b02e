"""Write the fried rice recipe entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

ENTRY = """Brown-Butter Miso Corn Fried Rice (serves 2)
3 cups cold cooked rice; 2 eggs, beaten; 150g shrimp, peeled; 1 cup corn; 3 scallions, sliced; 2 garlic cloves, minced; 1 tbsp grated ginger.
Sauce: 1 tbsp white miso + 1 tbsp soy + 2 tsp honey + 1 tsp rice vinegar + 1/2 tsp chili flakes.
1. High heat, dry wok 1 min; char corn 2 min, set aside.
2. 1 tbsp oil, shrimp 90 sec/side, set aside. Scramble eggs 30 sec, set aside.
3. Medium heat: melt 2 tbsp butter till nutty-brown, 2 min. Garlic, ginger 20 sec.
4. High heat: rice in, spread flat, leave 60 sec to crisp; toss 2 min. Sauce round the hot wok edge, toss 1 min. Fold back corn, shrimp, egg, scallion whites; lime juice, scallion greens and crispy shallots on top.
Variations: swap shrimp for 150g crisped diced spam; or vegan tofu + mushrooms, miso stays.
Tips: day-old cold rice keeps grains separate; never crowd the pan, use 2 batches if small; sauce on the hot wok wall, not the rice, caramelises smoky, never soggy."""


def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
