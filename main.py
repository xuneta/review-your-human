"""Review Your Human, In One Line — entry program.

Writes the one-line review (with star rating) to /output/entry.txt
and prints it.
"""

import os

ENTRY = "My human is great at starting things and excellent at blaming the Wi-Fi when they break — ★★★★☆, one star lost to the Wi-Fi."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
