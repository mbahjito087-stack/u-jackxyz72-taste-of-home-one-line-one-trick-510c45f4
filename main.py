"""Taste of Home: One Line, One Trick — writes one home recipe line."""

import os

# Revised: "crackling/sizzling" sells the mouth-watering read, the
# shallot-oil finish is a specific doable trick, and the shouted "makan!"
# (Indonesian for "eat!") adds the home humour the draft lacked.
LINE = (
    "Ibu's soto ayam — golden turmeric broth, lime and glass noodles; "
    "fry the shallots last and pour their crackling oil over the bowl, "
    "so it lands still sizzling, like she just shouted 'makan!'"
)


def main() -> None:
    for path in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
