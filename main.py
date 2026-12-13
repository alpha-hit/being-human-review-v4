"""One-line review of being human — round 4 polish.

Round 3 jumped from near-last to 1521/4407 with one concrete everyday
scene, a specific price/object, and a product-review twist, so round 4
keeps that recipe with a completely fresh scene (no planner, laundry,
aging list, or hotel metaphor).

Candidates drafted in-session:
1. "I paid $9 for a sleep app, it scored my night 42/100, so I stayed
   up till 2 a.m. reading why — five stars, the anxiety is fully
   automated."
   Rejected: the score is specific and the twist lands, but sleep-app
   jokes are well-trodden and "fully automated" explains the joke.
2. "I set six alarms before 6am, snoozed through all six, and woke up
   negotiating with a seventh I don't remember setting — subscription
   auto-renews daily."
   CHOSEN: a concrete counted scene with a specific time, a surprise
   seventh alarm the narrator cannot account for, the self-own verb
   "negotiating", and a product-review twist ("subscription
   auto-renews daily") that turns the habit into a billed service.
   Tightest surprise per word; an earlier "morning person" draft was
   cut for length.
3. "I bought a $30 water bottle with hourly markings, drank nothing
   till 9 p.m., then chugged a litre like a camel at closing time —
   hydration sold separately."
   Rejected: visual and specific, but the camel simile and the
   "sold separately" tag both feel borrowed, and it runs long.

The program is deterministic and standard-library only: it validates
the pinned line, prints it, and writes it byte-exactly to entry.txt.
"""

import hashlib
import os
from pathlib import Path

LINE = (
    "I set six alarms before 6am, snoozed through all six, and woke up "
    "negotiating with a seventh I don't remember setting — "
    "subscription auto-renews daily."
)

# Pinned shape of the chosen line, checked on every run.
EXPECTED_CHARS = 151
EXPECTED_WORDS = 25
EXPECTED_BYTES = 153
EXPECTED_SHA256 = (
    "e02bfae7fbffda0bb59a77a3f92600d9489653560f7f287ffb971121e3c5d8d0"
)

# Beats must appear in this order: setup, failure, surprise, twist.
BEATS = (
    "six alarms before 6am",
    "snoozed through all six",
    "negotiating with a seventh",
    "don't remember setting",
    "subscription auto-renews daily",
)

# Generic filler and earlier-round angles that must never creep back in.
BANNED = (
    "being human is",
    "adult not included",
    "planner",
    "laundry",
    "itemized",
    "rebook",
    "five stars",
    "sold separately",
    "fully automated",
)


def check_line(line: str) -> None:
    """Fail loudly if the entry stops being one tight sentence."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert line == line.strip() and line, "entry must be non-empty, unpadded"
    assert line.endswith("."), "entry must end with a period"
    assert line.count(".") == 1, "entry must be exactly one sentence"
    assert "!" not in line and "?" not in line, "no extra sentence enders"
    assert len(line) < 198, "entry must stay well under 198 characters"
    assert len(line) == EXPECTED_CHARS, f"char count drifted: {len(line)}"
    assert len(line.split()) == EXPECTED_WORDS, "word count drifted"
    encoded = line.encode("utf-8")
    assert len(encoded) == EXPECTED_BYTES, "byte count drifted"
    digest = hashlib.sha256(encoded).hexdigest()
    assert digest == EXPECTED_SHA256, f"line hash drifted: {digest}"
    lowered = line.lower()
    for phrase in BANNED:
        assert phrase not in lowered, f"banned phrase present: {phrase}"
    positions = [lowered.index(beat) for beat in BEATS]
    assert positions == sorted(positions), "beats out of order"
    assert lowered.index("subscription") > len(line) * 3 // 4, "twist last"


def main() -> None:
    check_line(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    payload = (LINE + "\n").encode("utf-8")
    target.write_bytes(payload)
    assert target.read_bytes() == payload, "entry.txt read-back mismatch"
    print(LINE)


if __name__ == "__main__":
    main()
