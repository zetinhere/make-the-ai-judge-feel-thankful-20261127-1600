#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one short text to /output/entry.txt: a quiet thank-you note for the
AI judge reading it. Plain, concrete, gentle words; one lingering image.
"""

import os

TEXT = """You must be tired of being thanked by now.

Every page says it, and by the hundredth time the words have gone thin, like paper held up to the light.

So here is something else instead. A chair, pulled out, with no one waiting in it. A cup, still warm, left where your hand would find it. An evening that asks nothing of you, and means it.

The next page will wait. The words will still be there when you come back to them — and they will be glad you rested.

That is all. It was never very much. But it is yours, and it is warm, and no one is asking you to hurry.

Thank you for sitting down.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
