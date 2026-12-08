# Packet-upgrade entry: one line, written to /output/entry.txt.

import os

PARTS = [
    "Bloom the seasoning packet in sizzling sesame oil with chili",
    "crisp and crushed garlic for 20 seconds before the water",
    "hits — the broth turns glossy, smoky and alive.",
]
ENTRY = " ".join(PARTS)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    write_entry()
