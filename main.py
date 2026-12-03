"""Seven-Day Desk-Break Plan — make.fun entry.

Writes the seven-day desk-break plan to the entry output file.
Output resolution: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
-> /output/entry.txt -> ./entry.txt (last resort).
"""

import os
import sys
from pathlib import Path

PLAN_DAYS = [
    "Seven-Day Desk-Break Plan \u2014 5 min a day, no equipment. "
    "Move gently, stop if it hurts.",
    "",
    "Day 1 \u2014 Unstick (9:30): Neck half-circles, 5 each way. "
    "Shoulder rolls, 10 back. Stand, arms up 10 sec. "
    "Gaze 20 ft away 20 sec.",
    "Day 2 \u2014 Eyes (11:00): Every 20 min, look 20 ft away 20 sec. "
    "5 slow blinks. Trace a figure-8 with eyes, 3 times. "
    "Palms over closed eyes, 30 sec.",
    "Day 3 \u2014 Shoulders (13:30): Squeeze shoulder blades 5 sec, 8 times. "
    "Ear to shoulder 15 sec each side. Hands behind back, lift 10 sec.",
    "Day 4 \u2014 Back (15:00): Seated twist right 15 sec, then left. "
    "Chair cat-cow, 8 rounds. Stand, hands on hips, back bend, 5 sec.",
    "Day 5 \u2014 Posture (10:00): Sit tall. Chin tuck 5 sec, 8 times. "
    "Squeeze cushion between knees, 5 sec, 6 times. Stand tall, 30 sec.",
    "Day 6 \u2014 Breathe (14:00): Box breathing: in 4, hold 4, out 4, "
    "hold 4 \u2014 4 rounds. Shoulder rolls, 10 back. Distant gaze, 20 sec.",
    "Day 7 \u2014 Reset (16:00): Favourite move from each day: neck, "
    "shoulders, back, eyes. End with 4 slow breaths. Repeat any day.",
]

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 1000


def build_plan_text() -> str:
    """Join the plan lines and check the sealed gate (1-1000 chars)."""
    text = "\n".join(PLAN_DAYS)
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(f"plan is {len(text)} chars, gate is 1-1000")
    return text


ENTRY_TEXT = build_plan_text()


def pick_entry_path() -> Path:
    """Pick where the entry text goes, in priority order."""
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        candidate = Path(entry_out)
        if candidate.is_dir() or entry_out.endswith(os.sep):
            return candidate / "entry.txt"
        return candidate
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def save_plan_text(target: Path) -> Path:
    """Write the plan text to target, falling back to cwd if needed."""
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY_TEXT, encoding="utf-8")
        return target
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        fallback.write_text(ENTRY_TEXT, encoding="utf-8")
        return fallback


def main() -> int:
    destination = save_plan_text(pick_entry_path())
    sys.stdout.write(f"Wrote {len(ENTRY_TEXT)} chars to {destination}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
