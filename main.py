"""Entry for the make.fun bounty "Lock the Character, Lock the Look" ($2)."""

import os

LINE = (
    'Character lock: "Same character every frame — [age/build], '
    '[hair: color, length, style], [signature outfit + colors], '
    '[one unmistakable accessory], same face, same proportions; '
    'change only pose, expression, and background." '
    'Example: "Same character every frame — 20s slim girl, chin-length black bob, '
    'oversized red hoodie, silver star earring, same face, same proportions; '
    'change only pose, expression, and background."'
)


def main() -> None:
    """Print the entry line and write it to entry.txt when an output dir is set."""
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
