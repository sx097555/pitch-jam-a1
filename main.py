"""Last Bus Home — a four-line game pitch for The Hundred-Play Pitch Jam.

Writes the pitch to /output/entry.txt: exactly four lines (Name, Hook,
Core loop, Why replay), within 120 words and 800 characters.

Replay hook: every night a new set of 8 riders boards from a deck of 100
hand-written strangers, riders remember how you treated them on earlier
nights, and the bus log fills in as you meet them all.
"""

import os

LINES = [
    "Name: Last Bus Home",
    "Hook: You drive the last bus home, and every passenger is a stranger with a secret stop.",
    "Core loop: In the first 30 seconds your first rider boards \u2014 a chef carrying a live octopus \u2014 and you pick their stop, dodge roadworks, and decide whether to trust their directions.",
    "Why replay: Each night 8 of 100 hand-written riders board in a new order, and your bus log fills in as you meet them all \u2014 riders remember how you treated them, one wrong stop costs a star, and five stars unlocks the dawn route.",
]

ENTRY = "\n".join(LINES)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
