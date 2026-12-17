"""Cat's Out-of-Office.

Writes the one-line out-of-office auto-reply a cat sets up while its
human is on vacation in Bali: the house is listed, the good chair is
kept, and the human's return on Monday is downgraded to an application
the cat will merely consider.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def auto_reply_line() -> str:
    """The cat's out-of-office auto-reply, punchline last."""
    opening = "Out of office: my human is in Bali."
    coup = "I have listed the house, kept the good chair,"
    verdict = "and will consider her application to return on Monday."
    return f"{opening} {coup} {verdict}"


def check_line(line: str) -> str:
    """Enforce the gate: one line of 1 to 200 characters, not only space.

    Also rejects stray surrounding whitespace, so the judged text is
    exactly the auto-reply and nothing else.
    """
    if line != line.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    return line


def write_entry(path: str = OUTPUT_PATH) -> str:
    line = check_line(auto_reply_line())
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


if __name__ == "__main__":
    print(write_entry())
