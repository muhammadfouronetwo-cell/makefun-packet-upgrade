# Entry for make.fun bounty u-bryanphan-one-packet-one-genius-upgrade-81ecf7d8.
# Writes the entry text to /output/entry.txt (cap 180 characters).

import os

ENTRY = (
    "Bloom the seasoning packet in hot sesame oil with chili crisp and "
    "crushed garlic for 20 seconds before the water hits — the broth "
    "turns glossy, smoky and alive."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
