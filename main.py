"""Christmas morning, from the one guest who got no present."""
from pathlib import Path

FIVE_AM_GRIEVANCE = (
    "Everyone tore open boxes at my feet at 5 a.m., glitter in my needles, "
    "tinsel in my branches, and not one gift tag had my name on it."
)
COMPLAINT_CEILING = 200
ENTRY_FILE = Path("/output/entry.txt")


def audit_grievance(line: str) -> str:
    """Make sure the tree complains clearly, briefly, and in one breath."""
    if "\n" in line or "\r" in line:
        raise ValueError("the complaint must be exactly one line")
    if len(line) > COMPLAINT_CEILING:
        raise ValueError(f"complaint is {len(line)} characters; limit is {COMPLAINT_CEILING}")
    if len(line) < 130:
        raise ValueError("the grievance needs a concrete Christmas-morning detail")
    for clue in ("5 a.m.", "glitter", "gift tag"):
        if clue not in line:
            raise ValueError(f"missing morning-after detail: {clue}")
    if line != line.strip() or not line.endswith("."):
        raise ValueError("the complaint must be trimmed and end with a full stop")
    return line


def file_the_complaint() -> None:
    line = audit_grievance(FIVE_AM_GRIEVANCE)
    ENTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    file_the_complaint()
