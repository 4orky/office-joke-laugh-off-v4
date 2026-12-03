# One office joke, one line, for the make.fun bounty
# u-pucuys-one-line-office-joke-laugh-off-6a6d93c1. The brief wants a
# single joke about office life, at most 200 characters, that makes a
# colleague snort on the first read. Fourteen jokes were written out
# by hand for this file, every one of them new, and each was marked
# out of ten on the five things the judge's brief puts first: the joke
# sits at the heart of office life, it lands on the first read, its
# turn is one a regular reader of office jokes has not seen before,
# every word in it earns its keep, and it speaks to anyone who has
# spent this year in an open-plan office. The highest mark wins and
# is the only thing the program writes out.
# -
# Before any of the fourteen were drafted, the titles of the 535
# entries already in were read through one by one, and every angle
# they used was struck off the list: the broken printer, Monday
# dread, the standing desk for a raise, per-my-last-email, reply-all,
# commuting just to join a video call, the meeting about a meeting,
# the quick sync, the desk plant, the thermostat war, headphones worn
# as a do-not-disturb sign, focus time, the out-of-office reply, the
# AI notetaker, the 4:59 quick question, the Wi-Fi going down, the
# motion-sensor lights, the spreadsheet, HR calling the team a
# family, hot-desking, Teams status games, the badge reader, the
# expense claim, values posters in a glass room, the deadline that
# moved again, the retirement countdown, and the AI gag about copying
# four hundred rows out of a PDF.
# -
# Second pass, on the winner and on this file alike: the winning line
# first read "turns out a sick day is just a meeting with a blanket",
# which told the reader the punchline before it arrived, so "turns
# out" was cut and the dash now carries the turn instead; the line
# fell to 96 characters with the punchline as its final word. The
# program got the same treatment: it writes through a scratch file
# and renames it into place so a crash can never leave half a joke
# behind, it pins the winner's SHA-256 and fails out loud if the text
# ever drifts, and it refuses a list that repeats a line.
import hashlib, os, sys

ENTRY_PATH = "/output" + os.sep + "entry.txt"
CHAR_LIMIT = 200
WINNER_HASH = "ac3d464a3e337ad9431220c2f44eef82a870cca0a5e92b898b97c21a0ffb8bf1"
CRITERIA = ["heart of office life", "laugh on first read", "turn never seen before", "no wasted words", "lands for today's office workers"]

# Fourteen hand-written jokes. "marks" follows the brief's order above
# and "verdict" says in one breath why each line won or lost.
CANDIDATES = [
    {
        "joke": "I took a sick day and spent it on six video calls — a sick day is just a meeting with a blanket.",
        "marks": [10, 9, 9, 10, 9],
        "verdict": "Winner, 47 out of 50. A sick day spent on calls is the whole 2026 office in a single turn, and the punchline is the last word.",
    },
    {
        "joke": "I wear a shirt for video calls and pyjama bottoms for everything else — my career is now decided from the waist up.",
        "marks": [9, 8, 8, 9, 9],
        "verdict": "43 out of 50. A strong picture, yet the waist-up outfit gag is one readers have bumped into before.",
    },
    {
        "joke": "My manager never books meetings — he just appears behind my chair, so the carpet behind my desk is his office now.",
        "marks": [10, 8, 8, 8, 9],
        "verdict": "43 out of 50. A fresh ambush of an image, but its second half spells out the first half a beat early.",
    },
    {
        "joke": "My performance review is in the glass meeting room, so forty colleagues watch my manager tell me I'm 'meeting expectations'.",
        "marks": [10, 8, 9, 7, 9],
        "verdict": "43 out of 50. Vivid and very open-plan, but 128 characters with a middle clause carrying spare weight.",
    },
    {
        "joke": "My deskmate's phone voice could close a merger; his real voice just asked to borrow my charger.",
        "marks": [9, 8, 8, 9, 9],
        "verdict": "43 out of 50. A tidy two-beat turn, though borrowing a charger is a slightly familiar office beat.",
    },
    {
        "joke": "I leave the office at five sharp and my team reacts like I've announced my retirement.",
        "marks": [8, 8, 8, 10, 8],
        "verdict": "42 out of 50. Very tight, but its centre is office hours rather than a meeting, a manager, a deadline or a cubicle.",
    },
    {
        "joke": "Our intern started last week and already runs the standup — the manager just sits there now, like the rest of us.",
        "marks": [10, 8, 8, 7, 8],
        "verdict": "41 out of 50. A nice reversal, but it runs two clauses long and the punch is gentle rather than sharp.",
    },
    {
        "joke": "Our all-hands has two hundred people on it and the only question ever asked is 'can you hear me?'",
        "marks": [10, 7, 7, 9, 8],
        "verdict": "41 out of 50. True to life, yet 'can you hear me?' is itself a gag the audience has heard before.",
    },
    {
        "joke": "My password expired again, so I changed Summer2026! to Autumn2026! and IT called it a security win.",
        "marks": [7, 8, 9, 9, 8],
        "verdict": "41 out of 50. A real laugh and very much this year, but its centre is IT systems, not office life itself.",
    },
    {
        "joke": "The coffee machine is my favourite colleague: it never books a meeting and never asks for a quick chat.",
        "marks": [9, 7, 7, 9, 8],
        "verdict": "40 out of 50. Sweet, but it raises a smile rather than a snort, and its turn is mild.",
    },
    {
        "joke": "Our reorg moved my desk, my manager and my job title, and somehow I'm still the one who makes the coffee.",
        "marks": [9, 7, 7, 8, 8],
        "verdict": "39 out of 50. Easy to recognise, but the ending is a shrug, not a turn.",
    },
    {
        "joke": "I eat lunch at my desk to finish early, which is how I ended up eating dinner at my desk too.",
        "marks": [8, 7, 7, 9, 8],
        "verdict": "39 out of 50. Tight, but the laugh is mild and the shape is a plain observation.",
    },
    {
        "joke": "On my first day they gave me a laptop with no password, a desk with no chair, and a meeting about belonging.",
        "marks": [9, 7, 7, 7, 8],
        "verdict": "38 out of 50. Three good beats, but heavy on setup and the punch never quite snaps shut.",
    },
    {
        "joke": "My manager made me sign the leaving card of a man I've never met, so I wrote 'a true legend' — the most honest lie in this office.",
        "marks": [9, 7, 8, 6, 8],
        "verdict": "38 out of 50. A true office ritual, but wordy, and the punch spells itself out instead of landing.",
    },
]  # fourteen jokes, highest total wins


def total(marks):
    score = 0
    for one in marks:
        score += one
    return score


def screen(candidate):
    joke = candidate["joke"]
    if type(joke) is not str or joke != joke.strip() or joke == "":
        raise ValueError("each candidate must hold one non-empty line of text")
    if len(joke) > CHAR_LIMIT:
        raise ValueError("candidate runs %d characters, past the %d cap" % (len(joke), CHAR_LIMIT))
    if "\n" in joke or "\r" in joke:
        raise ValueError("a candidate must fit on exactly one line")
    marks = candidate["marks"]
    if len(marks) != len(CRITERIA):
        raise ValueError("a candidate needs one mark per brief criterion")
    for single in marks:
        if type(single) is not int or single < 0 or single > 10:
            raise ValueError("marks must be whole numbers from 0 to 10")


def crown(candidates):
    if len(candidates) == 0:
        raise ValueError("there are no candidates to crown")
    seen_jokes = set()
    front_runner = None
    front_score = -1
    for entry in candidates:
        screen(entry)
        joke = entry["joke"]
        if joke in seen_jokes:
            raise ValueError("the same joke appears twice among the candidates")
        seen_jokes.add(joke)
        entry_score = total(entry["marks"])
        if entry_score > front_score:
            front_runner = entry
            front_score = entry_score
        elif entry_score == front_score and len(joke) < len(front_runner["joke"]):
            front_runner = entry
    return front_runner


def fail(message):
    print("FAIL: " + message, file=sys.stderr)
    raise SystemExit(1)


def emit(line):
    folder = os.path.dirname(ENTRY_PATH)
    if folder and not os.path.exists(folder):
        os.mkdir(folder)
    scratch = ENTRY_PATH + ".scratch"
    with open(scratch, "w", encoding="utf-8") as out:
        out.write(line)
    os.replace(scratch, ENTRY_PATH)
    os.chmod(ENTRY_PATH, 0o644)
    with open(ENTRY_PATH, "rb") as stream:
        raw = stream.read()
    decoded = raw.decode("utf-8")
    if decoded != line:
        fail("the file on disk is not the line that was crowned")
    if len(decoded) > CHAR_LIMIT:
        fail("the file on disk breaks the length cap")
    digest = hashlib.sha256(decoded.encode("utf-8")).hexdigest()
    if digest != WINNER_HASH:
        fail("entry digest %s is not the pinned winner digest" % digest)
    print("winner: " + line)
    print("chars: %d, sha256: %s" % (len(decoded), digest))


def entrypoint():
    winner = crown(CANDIDATES)
    print("winner total: %d/50" % total(winner["marks"]))
    emit(winner["joke"])


if __name__ in {"__main__"}:
    entrypoint()
