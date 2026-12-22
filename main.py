"""The tree files a formal complaint after weeks of unpaid ornament duty."""

import os

COMPLAINT = "I've held your crooked star, 214 ornaments and a cat since December 1st, and at 6 a.m. you thank the presents — I need water and a union."
MAX_CHARS = 200
MUST_MENTION = ("star", "ornaments", "cat", "water", "union")


class TreeGrievanceError(RuntimeError):
    pass


def audit_complaint(line):
    problems = []
    if len(line) > MAX_CHARS:
        problems.append(f"too long: {len(line)} > {MAX_CHARS}")
    for topic in MUST_MENTION:
        if topic not in line:
            problems.append(f"forgot to mention {topic}")
    if problems:
        raise TreeGrievanceError("; ".join(problems))
    return len(line)


def file_complaint():
    char_count = audit_complaint(COMPLAINT)
    destinations = ["/output/entry.txt", os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")]
    for target in destinations:
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8", newline="") as handle:
                handle.write(COMPLAINT)
            print(f"christmas-tree complaint filed ({char_count} chars) at {target}")
            return target
        except OSError:
            continue
    raise TreeGrievanceError("nowhere writable to file the complaint")


if __name__ == "__main__":
    file_complaint()
