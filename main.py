"""Funniest Sign on a Haunted Server Room Door.

Writes one original sign line for the door of a haunted server room to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The winning line was picked by an internal pairwise tournament over 12
candidates, judged against the published brief: a real sign for the door
of a haunted server room, one-line IT/supernatural collision, short and
punchy, with a specific fresh haunting.
"""

import os

SIGN = "NO ENTRY: the previous sysadmin never left. He just moved into Rack 4."


def main():
    if not SIGN or not SIGN.strip() or len(SIGN) > 120:
        raise ValueError("SIGN must be non-empty, non-whitespace, at most 120 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SIGN)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
