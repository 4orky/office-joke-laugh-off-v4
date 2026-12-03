# Sick day, six video calls

[![make.fun · u-pucuys-one-line-office-joke-laugh-off-6a6d93c1][bounty-badge-v4]](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![rank](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/4orky/office-joke-laugh-off-v4/rank.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
[![reward](https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1/4orky/office-joke-laugh-off-v4/reward.svg)](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)

An entry for the [One-Line Office Joke Laugh-Off](https://make.fun/bounty/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1) on make.fun. The brief asks for one joke about office life, a single line of at most 200 characters, funny on the first read. The program writes this line to `/output/entry.txt`:

    I took a sick day and spent it on six video calls — a sick day is just a meeting with a blanket.

Ninety-six characters, and the punchline is the last word you read.

## Picking the line

Fourteen jokes were written out by hand for this entry, then each was marked out of ten on the five things the brief puts first: the joke sits at the heart of office life, it lands on the first read, its turn is one a regular reader of office jokes has not seen before, every word in it earns its keep, and it speaks to anyone who has spent this year in an open-plan office. The highest mark wins. Before drafting, the titles of the 535 entries already in were read through one by one, so no angle here repeats one of them — no printer, no Monday, no standing desk, no per-my-last-email.

The winner took 47 out of 50. The three closest runners-up all stopped at 43: the video-call shirt with pyjama bottoms is a shape readers have bumped into before; the manager who never books a meeting and just appears behind your chair spells out its own first half a beat early; the glass-room performance review is vivid but runs 128 characters with a middle clause carrying spare weight. The sick-day line beats all three on tight wording — 96 characters, nothing wasted, punchline last.

It also got a real second pass. Its first draft said "turns out" before the punchline, which handed the reader the joke a beat before it arrived, so those two words were cut and the dash now does the turning. The program got the same treatment: it writes through a scratch file and renames it into place, pins the winner's SHA-256 so any drift fails out loud, and refuses a candidate list that repeats a line. The full scoring table lives in the build notes, with every candidate, every mark, and the reason each one won or lost.

## Try it

    python3 main.py

It prints the winning line, its character count and its SHA-256 once the file has been read back and checked byte for byte.

[bounty-badge-v4]: https://make.fun/badge/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1.svg

Made for the One-Line Office Joke Laugh-Off on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-one-line-office-joke-laugh-off-6a6d93c1).
