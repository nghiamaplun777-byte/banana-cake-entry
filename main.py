import os

LINE = (
    "One-Pound Banana Cake: 1 lb (454 g) each self-raising flour, soft butter, sugar, "
    "eggs (about 8) and very ripe bananas. Heat oven to 170C/340F; line a 23 cm tin. "
    "Beat butter and sugar until pale; beat in eggs one at a time with a spoon of flour. "
    "Mash the bananas and fold in with the remaining flour and a pinch of salt. "
    "Bake 55-65 minutes until a skewer comes out clean; cool 15 minutes in the tin. "
    "Variations: fold in 100 g chopped walnuts, or swirl 2 tbsp cocoa through half the batter. "
    "Tips: black-spotted bananas give the flavour; room-temperature eggs stop curdling; "
    "tent with foil if it browns fast; rest overnight for the moistest crumb."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
