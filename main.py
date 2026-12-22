"""The strangest gift tag under the Christmas tree.

One fictional gift tag, 100 characters: the tangled lights keep
their secret, and Mom gets a mystery instead of a decoration.
"""

import os

TAG = (
    "To: Mom. From: the tangled Christmas lights. "
    "One of us is dead, and we've all agreed not to say who."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, len(TAG)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAG)


if __name__ == "__main__":
    main()
