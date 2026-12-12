"""Print one instant-noodle Yelp review to entry.txt.

The whole entry is a single line spoken by the packet itself.  This
program deliberately does nothing clever with it: it checks the line
still obeys the bounty's shape, then writes exactly those characters
and no trailing newline, so the file the judge reads is the review
and nothing else.
"""

import os
from pathlib import Path


# Two stars, one very specific night, and a last clause that turns a
# snack into the proof of what he was hiding.
ENTRY = (
    "★★☆☆☆ He boiled me at 2:07, whispering to the kettle so his "
    "girlfriend wouldn't wake, then buried my wrapper under the "
    "untouched salad he bought for her; I'm not a snack, I'm evidence."
)

MAX_CHARACTERS = 199


def check_entry(text):
    """Refuse to emit anything that is not one short, non-empty line."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            "entry is %d characters; the limit is %d"
            % (len(text), MAX_CHARACTERS)
        )
    return text


def output_directory():
    """Where entry.txt belongs.

    The grader names a directory through MAKEFUN_OUTPUT_DIR and runs
    this file from an unrelated working directory with the repository
    mounted read-only, so the environment variable wins.  When it is
    absent (a person running the repo by hand), fall back to the
    folder holding this script rather than wherever they happen to
    be standing.
    """
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named:
        return Path(named)
    return Path(__file__).resolve().parent


def write_entry():
    """Write the checked review as UTF-8 and return its path."""
    text = check_entry(ENTRY)
    destination = output_directory()
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    # Bytes, not text mode: no newline translation, no added newline,
    # so the committed entry.txt and a grader run match byte for byte.
    target.write_bytes(text.encode("utf-8"))
    return target


def main():
    write_entry()


if __name__ == "__main__":
    main()
