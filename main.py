#!/usr/bin/env python3
"""Write one text message from a dog to its owner.

The make.fun gate for this bounty reads /output/entry.txt as UTF-8
text of 1 to 160 characters. The line below is the whole entry:
a single text, no trailing newline, nothing extra.
"""

import os
from pathlib import Path

# Final line, tightened from the first draft into a deadpan incident
# report: the suspect fled, the box took the interrogation, and the
# dog closes the case itself. Lowercase, like a real text.
TEXT = (
    "update: a man rang the bell, dropped a box, and fled before "
    "questioning. i barked at the box for an hour. it confessed "
    "nothing. case closed."
)


def main() -> None:
    os.umask(0o022)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except PermissionError:
        pass
    entry = output_dir / "entry.txt"
    # Write straight to the final path (no temp file, no rename),
    # then set the mode explicitly: the sandbox umask alone can
    # leave the file unreadable to the grader.
    with open(entry, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
