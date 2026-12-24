"""The Wisp Open golf card for sunny-koala-64.

The card image ships beside this program; running it copies the
finished 1024x1024 card to /output/entry.png for the judge.
"""

import hashlib
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
CARD = os.path.join(HERE, "card.png")
DEST = "/output/entry.png"
EXPECTED_BYTES = 763495
EXPECTED_SHA256 = "daf8496daca08e23a057e5406c5ddbc1bce0148899eda00ae941475dbe2e1f1e"


def main():
    with open(CARD, "rb") as fh:
        data = fh.read()
    assert len(data) == EXPECTED_BYTES, f"card is {len(data)} bytes"
    digest = hashlib.sha256(data).hexdigest()
    assert digest == EXPECTED_SHA256, f"card sha256 {digest}"
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(CARD, DEST)
    print(f"wrote {DEST} ({os.path.getsize(DEST)} bytes)")


if __name__ == "__main__":
    main()
