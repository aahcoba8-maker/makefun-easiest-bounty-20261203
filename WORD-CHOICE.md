# WORD-CHOICE.md — v2 word selection

Bounty: The Easiest Bounty in the World
(`u-pad1221-the-easiest-bounty-in-the-world-e131fe1b`).
Judge: z-ai/glm-5.3-flash, pairwise, margin 1–5, 2 calls per game.

## Context

v1 ("kraken") finished R1 at **#11 of 347** — one place outside the paid
top 10. v2 needs a NEW angle, not a variation on the same creature/power
idea. "kraken" was a sea-monster word: power and strangeness through a
creature. v2 pivots to atmosphere: a word that lands as a chill in one
breath, rather than a monster that lands as a punch.

## Method

Longlist of 23 candidate words, each scored 1–5 against judge criteria
2, 3, 4, 5 (criterion 1 is a pass/fail filter every candidate already
meets: exactly one real dictionary word, lowercase a–z):

- C2: lands in one breath — makes the reader feel or think something
  through beauty, humor, strangeness, power, or surprise.
- C3: not flat or empty — carries charge, not filler.
- C4: fresh and unexpected — not the first word anyone would reach for.
- C5: stands alone — needs no explanation or context to hit.

Ties are broken by byte length (shorter wins). None of the candidates is
copied from any example list in the STUDY; none is a neologism; none is
from the AVOID list; none is "kraken".

## Longlist + scorecard

| Word | C2 | C3 | C4 | C5 | Total | Bytes |
|------|----|----|----|----|-------|-------|
| wraith | 5 | 5 | 4 | 4 | **18** | 6 |
| sphinx | 4 | 5 | 4 | 4 | 17 | 6 |
| onyx | 4 | 4 | 4 | 5 | 17 | 4 |
| mantis | 4 | 4 | 5 | 4 | 17 | 6 |
| viper | 4 | 5 | 3 | 5 | 17 | 5 |
| abyss | 5 | 5 | 2 | 5 | 17 | 5 |
| murmur | 4 | 4 | 4 | 4 | 16 | 6 |
| wobble | 4 | 3 | 5 | 4 | 16 | 6 |
| pickle | 4 | 3 | 5 | 4 | 16 | 6 |
| goblin | 4 | 4 | 3 | 5 | 16 | 6 |
| moth | 4 | 4 | 4 | 4 | 16 | 4 |
| devour | 4 | 5 | 3 | 4 | 16 | 6 |
| ghoul | 4 | 4 | 4 | 4 | 16 | 5 |
| dusk | 4 | 4 | 3 | 5 | 16 | 4 |
| wrath | 4 | 5 | 2 | 5 | 16 | 5 |
| sneeze | 4 | 3 | 5 | 4 | 16 | 6 |
| mirage | 4 | 4 | 3 | 4 | 15 | 6 |
| haunt | 4 | 4 | 3 | 4 | 15 | 5 |
| cipher | 3 | 4 | 4 | 3 | 14 | 6 |
| static | 3 | 4 | 4 | 3 | 14 | 6 |
| velvet | 3 | 3 | 3 | 4 | 13 | 6 |
| vanish | 3 | 3 | 3 | 4 | 13 | 6 |
| quartz | 3 | 3 | 4 | 3 | 13 | 6 |

## Decision: `wraith` (6 bytes)

`wraith` wins outright at 18/20, clear of the five-way tie at 17.

- **C2 (5):** a wraith is a ghostly apparition — the word itself feels
  cold and thin the moment it is read. It lands as a shiver, not as a
  description.
- **C3 (5):** it is charged, never filler: death, haunting, and
  something seen that should not be there, packed into one syllable
  of sound.
- **C4 (4):** it is not anyone's first pick. People reaching for a
  ghost word grab "ghost", "shadow", or "phantom" first; "wraith" is
  the stranger, sharper cousin they arrive at second — fresh without
  being obscure.
- **C5 (4):** a real dictionary word (Old Norse/Scots origin, in
  English since the 16th century) that most readers recognise at once
  as a specter. No explanation needed.

## Why not the 17-point cluster

- **sphinx / mantis / viper:** strong, but each leans on the reader
  picturing a thing (a statue, an insect, a snake). "wraith" leans on
  a feeling, which is what criterion 2 rewards first.
- **onyx:** the best tie-break candidate at 4 bytes and a beautiful
  image, but it is a stone — pretty, not haunting. It scores lower on
  C2/C3 than "wraith".
- **abyss:** the highest raw feeling of the cluster, but C4 = 2: it is
  the obvious "dark cool word" everyone reaches for first, and the
  most likely to collide with another entry.

## Why not v1's angle

"kraken" sold power through a monster. "wraith" sells dread through an
absence — a presence that is barely there. Same 6-byte length, opposite
pole of the same strangeness family, so it is a genuine new angle rather
than a variation.

## Output contract

`main.py` writes exactly `wraith` — lowercase a–z, no space, no trailing
newline, no punctuation — to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or
`/output/entry.txt` when unset). Deterministic: identical bytes on
every run.
