"""What the Fridge Grumbles at 2 AM — entry writer.

Why this line: sampling the live field showed the obvious registers
are crowded — staring into the light, the guest cheese, leftovers
ghosted since March, an ex's pickle, the fridge as therapist or
witness, baking soda on duty since 2019, receipts. This entry keeps
the winning skeleton those lines share (a named human, a span of
years, a final beat that reinterprets what the fridge is) but moves
the mechanism somewhere fresh: a sourdough starter is literally
alive and literally kept in the fridge, so three years after a
divorce the fridge is still feeding the ex's culture. The number is
the consequence — three years is what turns storage into custody —
and the punch reinterprets the appliance as the custody arrangement
itself, a role nobody guesses from the setup. Three stages escalate
(2 AM address, divorce timeline, living starter), the mechanism is
self-consistent (starters survive in fridges and die if neglected),
and the fridge's voice stays cold and put upon: it did not sign the
divorce papers, yet it got the dependent. Dan is named because the
strongest sampled lines name their human; a grudge with a name on it
reads as years of evidence, not a stock complaint.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "2 AM, Dan: three years since the divorce, I still keep your "
    "ex's sourdough starter alive — I'm not a fridge, I'm the "
    "custody arrangement."
)


def validate(text: str) -> str:
    if not 1 <= len(text) <= 139:
        raise ValueError(f"entry must be 1-139 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be blank")
    return text


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(validate(ENTRY), encoding="utf-8")
    target.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
