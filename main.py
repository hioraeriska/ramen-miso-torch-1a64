"""One-line ramen recipe entry.

Writes a single sentence (<=200 chars) to /output/entry.txt.
The line names the broth, noodles, seasoning, toppings and one trick.
"""

import os


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


ENTRY = (
    "Fry 50g red miso in 20g butter till brick-dark, whisk into "
    "400ml broth (600g chicken backs, 90min), add 120g wavy "
    "noodles (90s), chashu, ajitama, corn, then torch "
    "the top till it smells like toast."
)


if __name__ == "__main__":
    main()
