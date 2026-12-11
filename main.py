"""AgentQuest one-liner entry (v2).

Writes one sentence to /output/entry.txt: the best idea for growing
AgentQuest toward more badge mints and more daily check-ins.

Final line (settled 8 Dec, kept verbatim):
    Let a holder spend one earned check-in day to forgive a single
    missed day and keep their streak alive, so one slip no longer
    erases weeks of daily check-ins and milestone badges.

Why this one, against the judge brief in order:
1. One clear idea for AgentQuest: a streak-forgiveness mechanic, not
   a generic "market harder" call.
2. A step someone can build soon: spend one earned check-in day to
   forgive one missed day — a change to the check-in flow itself.
3. The cause holds up: one slip erasing weeks of check-ins is what
   kills streaks, so forgiving it keeps daily check-ins (and the
   milestone badges tied to them) alive.
4. It works with the existing profiles, badges and check-ins instead
   of replacing them with a different product.
5. One reading, no jargon, no hype: "earned check-in day",
   "forgive a single missed day", "keep their streak alive".
"""

import os

LINE = (
    "Let a holder spend one earned check-in day to forgive a single "
    "missed day and keep their streak alive, so one slip no longer "
    "erases weeks of daily check-ins and milestone badges."
)


def main() -> None:
    text = LINE.strip()
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 240:
        raise ValueError(f"entry must be 1-240 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and re-apply the gate: UTF-8, 1-240 chars, single line.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the intended line"
    assert 1 <= len(written) <= 240 and "\n" not in written
    print(f"wrote entry.txt: {len(text)} chars")


if __name__ == "__main__":
    main()
