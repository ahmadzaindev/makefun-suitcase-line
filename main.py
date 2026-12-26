#!/usr/bin/env python3
"""One Line From Your Suitcase After the Trip."""
import os

LIMIT = 160
CANDIDATES = [
    "3 kg of souvenir mugs, one broken wheel, airport puddles—and you left me unopened by the door a week. I kept your dirty socks. You're welcome.",
    "You sat on me to zip three extra jumpers in, then acted surprised at the airport when I weighed more than you.",
    "I survived the baggage carousel, a leaking shampoo bottle, and your cousin's driveway. The hallway for a week finished me.",
    "Souvenir snow globes, wet swim shorts, one shoe without its pair — I carried it all and got left by the door.",
    "Next trip, pack half as much and open me when we get home; I am still holding your damp towel hostage.",
]
SPECIFIC = ["souvenir", "broken wheel", "puddles", "unopened", "dirty socks", "carousel", "shampoo", "snow globes", "damp towel", "zip"]


def score(text):
    """Reward concrete detail, a late twist, and dense wording."""
    if len(text) > LIMIT or not text.strip():
        return -10**9
    low = text.lower()
    detail = sum(3 for word in SPECIFIC if word in low)
    tail = text[len(text) * 2 // 3:]
    twist = 6 if any(mark in tail for mark in ("—", ".", ";")) else 0
    numbers = 4 if any(ch.isdigit() for ch in text) else 0
    scene = 5 if "door" in low and "week" in low else 0
    density = len(set(low.split())) / max(len(text), 1) * 12
    return detail + twist + numbers + scene + density


def main():
    winner = max(CANDIDATES, key=score)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(winner + "\n")
    try:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(winner + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
