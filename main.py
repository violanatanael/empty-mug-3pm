"""Three Coffees and One Secret.

A mug that has held three coffees and one secret since morning
finally speaks up at 3:04 p.m., before honesty reaches the inbox.
"""

import os

MESSAGE = (
    "3:04 p.m. I've held three coffees and one secret for you today. "
    "I'm empty, you're fading — refill me before we both start "
    "answering emails honestly."
)


def check_message():
    count = len(MESSAGE)
    if count > 160:
        raise SystemExit(f"message is {count} characters, over the 160 cap")
    if count == 0:
        raise SystemExit("message must not be empty")
    return count


def publish():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE + "\n")
    os.chmod(destination, 0o644)
    return destination


def main():
    total = check_message()
    written = publish()
    print(f"wrote {written} ({total} characters)")


if __name__ == "__main__":
    main()
