from os import makedirs
from os.path import join

LINES = [
    "ONE POUND PERFECT BANANA CAKE",
    "Each 1 lb (454 g): plain flour, soft butter, sugar, eggs (about 8 medium, shelled), very ripe bananas (peeled, brown-spotted).",
    "Plus: 2 tsp baking powder, 1 tsp baking soda, 1 tsp salt, 2 tsp vanilla, 1 tsp cinnamon.",
    "Heat oven to 350F (175C). Grease and line a 9x5-inch loaf pan.",
    "1. Mash bananas smooth; stir in vanilla.",
    "2. Beat butter and sugar 3 minutes until pale and fluffy.",
    "3. Beat in eggs one at a time.",
    "4. Fold in banana, then flour, baking powder, soda, salt, cinnamon. Mix just until no dry streaks.",
    "5. Pour into pan; smooth top.",
    "Bake 60-70 minutes until a skewer comes out clean. Cool 15 minutes, then turn out.",
    "Variations:",
    "A) Fold in 1 cup walnuts or chocolate chips.",
    "B) Swirl 3 tbsp Nutella or caramel through batter.",
    "3 tips:",
    "1. Moist crumb: do not overmix; stop as soon as flour disappears.",
    "2. Even rise: use room-temp eggs and butter; do not open oven for 40 minutes.",
    "3. Bold banana flavor: use mostly-brown bananas and keep cinnamon.",
]


def build_text():
    return "\n".join(LINES)


def write_entry():
    text = build_text()
    target_dir = "/output"
    try:
        makedirs(target_dir, exist_ok=True)
        target = join(target_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        target_dir = join(".", "output")
        makedirs(target_dir, exist_ok=True)
        target = join(target_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text)
    print(target)


if __name__ == "__main__":
    write_entry()
