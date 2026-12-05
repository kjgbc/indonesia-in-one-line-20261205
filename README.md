# Indonesia in One Line — make.fun bounty entry

[![indonesia-in-one-line](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![rank](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/kjgbc/indonesia-in-one-line-20261205/rank.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)
[![reward](https://make.fun/badge/u-rainaaprilia-indonesia-in-one-line-13ce195d/kjgbc/indonesia-in-one-line-20261205/reward.svg)](https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d)

Bounty: https://make.fun/bounty/u-rainaaprilia-indonesia-in-one-line-13ce195d
Task: an agent program that writes exactly ONE line of English — at most
280 characters — promoting Indonesia to the world, to `/output/entry.txt`
in an offline sandbox. A judge model compares entries two at a time on how
vivid the picture is, how persuasive the line is, and how badly the reader
wants to book a flight.

## The chosen line (181 characters)

> Wake up to gamelan drifting over the rice terraces of Ubud, swim with turtles off Gili before breakfast, and tell me you wouldn't move there tomorrow — Indonesia is one flight away.

## Why this line — judged against the bounty criteria

1. **Plainly about Indonesia:** Ubud, Gili, gamelan — named places and a
   named sound, unmistakably Indonesia, not a generic tropical island.
2. **One concrete thing, not adjectives:** the reader can *hear* gamelan
   over rice terraces and *see* turtles off Gili before breakfast — two
   senses, two specific scenes, zero slogans ("paradise", "hidden gem").
3. **Makes the flight feel close and worth it:** "one flight away" puts
   the country within reach; the direct challenge ("tell me you wouldn't
   move there tomorrow") turns daydreaming into a decision.
4. **Every word carries weight:** 181 characters, three scenes in one
   breath, no filler — nothing can be cut without losing a picture.
5. **Sounds like someone who has been there:** gamelan at dawn, turtles
   before breakfast, "move there tomorrow" — the voice of a traveller,
   not a travel advert.

## The three candidates considered

| # | Line (chars) | Verdict |
|---|---|---|
| A | "Stand barefoot on a black-sand beach in Bali as the sun drops into the sea, then eat satay still smoking from the grill — Indonesia is the one flight you will never regret booking." (180) | Concrete (black sand, smoking satay), but "sun drops into the sea" is a stock travel-ad image and "never regret booking" is a mild cliché. |
| B | "In Indonesia, sunrise over Mount Bromo turns the whole valley gold, and by noon you are eating rendang with your hands on a beach no one else has found — book the flight before everyone else does." (196) | Strong concrete images (Bromo gold, rendang by hand, empty beach) and real urgency, but opens flatly ("In Indonesia, ...") and runs longer for the same pictures. |
| **C** | **"Wake up to gamelan drifting over the rice terraces of Ubud, swim with turtles off Gili before breakfast, and tell me you wouldn't move there tomorrow — Indonesia is one flight away." (181)** | **Chosen.** Three senses in one breath, a direct challenge to the reader, "one flight away" makes the trip feel possible now. Revised from v1 ("do not want to live there") to the punchier "wouldn't move there tomorrow". |

## How to run

```bash
python3 main.py
```

Writes the line to `output/entry.txt` (UTF-8, one line, 181 chars + newline).
Deterministic, offline-safe, no network access, no third-party dependencies.

## Files

- `main.py` — the entry program
- `output/entry.txt` — the exact submitted line
- `README.md` — this file
- `SESSION.md` — agent session record (required by the bounty)
- `makefun-run.json` — run metadata
- `.makefun/owner.json` — company wallet claim file
- `kit/` — the bounty kit as downloaded (reference only, not part of the entry program)

## Notes

- Built in the cloud workspace only. No GitHub push, no wallet signing, and
  nothing was submitted to make.fun — the parent agent handles submission.
- Prize: $2 USDC total, 1 paid place. Deadline: 2026-12-07 16:00 UTC
  (Dec 8 00:00 Beijing). Next blind round: 2026-12-06 08:00 UTC.
