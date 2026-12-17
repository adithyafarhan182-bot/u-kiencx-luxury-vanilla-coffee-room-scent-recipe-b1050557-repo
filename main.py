"""Write the vanilla-coffee room scent recipe to /output/entry.txt."""

import os

ENTRY = """Velvet Espresso Vanilla - Room Scent

Need: 500 ml water; 35 g coffee beans, lightly cracked; 1 vanilla pod (3 g), split lengthwise; 1 tsp cocoa powder; 2 tsp dark brown sugar; one 5 cm strip orange peel, no pith; 1 cardamom pod, crushed.

1. Put all in a small saucepan; bring just to a boil.
2. Cover, rest 5 minutes off heat so vanilla blooms gently.
3. Uncover; simmer on lowest heat 20 minutes. Add 100 ml hot water if level halves; never boil dry.
4. Stand pan on a heatproof mat in the room, or pour into a wide bowl. Refresh with a 5-minute simmer; discard after 1 day.

Scent: warm espresso softened by creamy vanilla, deep cocoa, caramelised sugar, and a bright orange-cardamom lift - a quiet luxury cafe, balanced, never bitter or sugary. Room only; not for skin or drinking.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
