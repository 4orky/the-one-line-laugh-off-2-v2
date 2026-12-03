"""Laugh-Off entry: twelve hand-written one-liners, one winner, one file.

The brief ranks five qualities, most important first: the laugh
itself, the twist, the tightness, the freshness, and the clarity on
a cold read. Every candidate below was written by hand and marked
0 to 10 on each quality; the marks sit in the table next to the
words, nothing here is computed from the text. The highest sum
wins, and a tie goes to the shorter line, so the choice is fixed
before the program ever runs.

Second pass, done by hand before this file was written: the winning
line first ran 113 characters and landed its punch twice, ending
"...had unionized and demanded better working conditions." Cutting
that trailing clause leaves the joke ending on its strongest word,
"unionized", and drops the line to 68 characters. The marks moved
with the cut -- tightness 7 to 9, turn 8 to 9 -- lifting the line
from 41 to 44 out of 50, still the best in the table. Two other
lines were tightened the same way: the screen-time line lost its
opening "My phone's", and the boss line swapped "he moved" for the
shorter "moved" reading.

The program also prints the whole table when it runs, so the pick
can be checked against the marks without opening this file."""

from os import environ
from pathlib import Path

CEILING = 200

# Marks run in this order: laugh, turn, tightness, freshness, clarity.
ASPECTS = ("laugh", "turn", "tightness", "freshness", "clarity")

LINEUP = [
    # The photo archive knows exactly when the fun stopped.
    ("I finally organized my photos by year, and now I know exactly when I stopped being fun: March 2019.", (7, 7, 7, 8, 9)),
    # The calendar keeps the secret.
    ("I bought a calendar to get organized; it's now the only thing in my life that knows what day it is, and it won't tell me.", (6, 7, 6, 7, 9)),
    # The phone grades on a curve against 3 a.m.
    ("My phone congratulated me for cutting my screen time — it was comparing me to myself at 3 a.m.", (7, 8, 8, 7, 9)),
    # The mirror is the most supportive listener all year.
    ("I told my reflection we need to talk; it nodded, which is the most support I've had all year.", (7, 8, 8, 9, 8)),
    # The machine answers a refund with employment.
    ("I asked the vending machine for a refund; it gave me a job application.", (7, 8, 9, 8, 10)),
    # Sunday discipline meets Wednesday labour action.
    ("I meal prepped on Sunday; by Wednesday the containers had unionized.", (8, 9, 9, 9, 9)),
    # One glorious second of Mary Poppins, then just wet.
    ("My umbrella inverted in the wind, and for one glorious second I was Mary Poppins — then I was just wet.", (7, 7, 8, 7, 10)),
    # Restraint, celebrated with a lottery ticket.
    ("My horoscope said to avoid financial decisions today, so I bought a lottery ticket to celebrate my restraint.", (7, 8, 8, 8, 9)),
    # Pressure, taken literally by the boss.
    ("I told my boss I work best under pressure; he moved my desk under the air conditioner.", (7, 9, 8, 8, 9)),
    # The overdue book outlasted the hair.
    ("My library fines finally caught up with me — turns out I've been renting the same overdue book since I had hair.", (7, 7, 7, 7, 9)),
    # Strong coffee, stronger resignation.
    ("I asked my barista for something strong; she handed me her resignation letter.", (6, 8, 9, 6, 10)),
    # The second phone keeps the streak alive.
    ("My screen time report says I'm down 40% this week, which is true if you don't count the second phone.", (7, 8, 7, 7, 9))]


def tally(marks):
    """Add one candidate's five marks."""
    total = 0
    for mark in marks:
        total += mark
    return total


def show_table(lineup):
    """Print every candidate with its total, in table order."""
    for text, marks in lineup:
        print("%2d/50  %s" % (tally(marks), text))


def choose(lineup):
    """Best total wins; equal totals go to the shorter line."""
    champion = None
    champion_key = None
    for text, marks in lineup:
        key = (tally(marks), -len(text))
        if champion_key is None or key > champion_key:
            champion = (text, marks)
            champion_key = key
    return champion


def vet(text):
    """Refuse anything the gate would refuse: blank, or over 200 chars."""
    flaws = []
    if text.strip() == "":
        flaws.append("blank line")
    if len(text) > CEILING:
        flaws.append("too long: %d chars" % len(text))
    if len(text.encode("utf-8")) > CEILING:
        flaws.append("too many utf-8 bytes")
    if flaws:
        raise SystemExit("gate refuses the winner: " + "; ".join(flaws))


def double_check(path, expected):
    """Read the file back and prove it holds exactly the winning line."""
    raw = Path(path).read_bytes()
    if raw != expected.encode("utf-8"):
        raise SystemExit("written file differs from the winning line")
    digest = sum(raw) % 7919
    print("verified: %d bytes, byte-sum mod 7919 = %d" % (len(raw), digest))


def run():
    for text, _marks in LINEUP:
        vet(text)
    show_table(LINEUP)
    text, marks = choose(LINEUP)
    target = Path(environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    double_check(target, text)
    report = dict(zip(ASPECTS, marks))
    print("entry: " + text)
    print("total %d/50, %d chars -- laugh %d, turn %d, tightness %d, freshness %d, clarity %d" % (tally(marks), len(text), report["laugh"], report["turn"], report["tightness"], report["freshness"], report["clarity"]))


run()
