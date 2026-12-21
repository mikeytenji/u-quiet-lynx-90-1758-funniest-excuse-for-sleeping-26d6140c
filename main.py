#!/usr/bin/env python3
"""Funniest excuse for sleeping through your alarm - make.fun entry.

Design notes (revision winner of a local pairwise tournament of 46
new-family candidates, scored per judge criterion in brief order: an
excuse for sleeping through an alarm and a funny one; the bigger
laugh with setup and payoff landing fast; fresh and specific rather
than a stock dead phone or broken alarm; something a real person
would mutter half asleep, with a believable detail that makes the
lie funnier; wastes no words):
- The first entry, a dry 86-character doorbell line, scored only
  about 56.8 percent in blind round 1 (rank 1565 of 5432): the
  misheard-sound family is saturated in a field that large and the
  laugh was too small. The revision pool therefore used only
  families the first pool and the mediocre neighbours (encore,
  rerun, dream commute, meeting vote) had not touched, at a fuller
  93 to 129 characters with two or three beats and the strongest
  beat last.
- The winner is a three-beat scene: the 7:00 alarm rang, the speaker
  counted down from ten to get up, and woke at 9:40 still somewhere
  around seven. The two exact times are the believable detail and
  the payoff at once - proof of sleeping through it, then the
  blackout number last. Against the live doorbell line it won 4-1
  per criterion (clearer excuse with the alarm named, bigger laugh,
  fresher family, more specific detail; the shorter live line kept
  only the wastes-no-words point), so the live entry was replaced.
- Runner-up, beaten 2-1 in the final: "Sorry, I got up at seven,
  felt how warm the bed still was, and climbed back in to say a
  proper goodbye" (103 chars, 24 of 25). Sweet and physical, but the
  alarm is only implied and the laugh is smaller than the countdown
  blackout. Semifinalists: the sleep podcast still whispering "just
  let go" (lost 0-2, niche next to the universal countdown) and the
  rain day "cancelled by management" (lost 1-2, no alarm named).
- Seven polish variants of the winner were tested; one won. Adding
  "woke at 9:40" to the bracket form beat it 3-1 (proof of sleeping
  through, a second time beat, same seven payoff, five characters
  longer). Rejected: dropping the exact time (detail lost), a rocket
  launch simile (a writer's gag, not a mutter), counting from five
  to three (a smaller failure), "get up at seven" (the doubled seven
  confuses clock and count), the shorter "I made it to seven" (the
  blackout implication goes flat, and the bigger laugh outranks
  saving words), and spelling out "half asleep" (the muttered
  "Sorry," already says it).
"""

import os

ENTRY = "Sorry, the 7:00 alarm rang, I counted down from ten to get up, and woke at 9:40 still somewhere around seven."


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def validate_entry(text):
    # Competition gate, checked on the raw entry with nothing stripped or
    # normalised away first, so a padded line cannot slip through by
    # being cleaned up before it is measured.
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 140, len(text)
    assert any(not ch.isspace() for ch in text), "not whitespace only"
    assert not text[0].isspace(), "no leading whitespace"
    assert not text[-1].isspace(), "no trailing whitespace"
    assert text == text.strip(), "no leading or trailing whitespace"
    for ch in text:
        code = ord(ch)
        # Reject every control character by code point: C0 controls
        # (which include the line feed and carriage return that would
        # break the one-line rule), DEL, and the C1 control range.
        assert code >= 32, code
        assert code != 127, code
        assert not 128 <= code <= 159, code
        # Unicode line and paragraph separators also end a line even
        # though they are not ASCII controls.
        assert code not in (8232, 8233), code
        # Lone surrogates are not valid UTF-8 text.
        assert not 55296 <= code <= 57343, code
    assert text == " ".join(text.split()), "single spaces, no padding"
    # Brief shape: one short spoken sentence, an excuse muttered half
    # asleep for sleeping through the alarm - not a snooze request.
    # Pin the visible signals so a future polish cannot trade the
    # brief shape away for a punchline that floats free of it: the
    # apologetic mutter first, the alarm named with its exact time,
    # the countdown that failed, the late waking time as proof, and
    # the strongest beat last, in one finished sentence with no other
    # sentence-ending punctuation inside it.
    assert text.startswith("Sorry,"), "half-asleep mutter first"
    assert "7:00 alarm rang" in text, "the alarm, named with its time"
    assert "counted down from ten" in text, "the failed countdown"
    assert "woke at 9:40" in text, "proof of sleeping through it"
    assert text.endswith("around seven."), "strongest beat last"
    assert text.endswith("."), "must end as a finished sentence"
    body = text[:-1]
    assert "." not in body, "one sentence only"
    assert "!" not in body, "one sentence only"
    assert "?" not in body, "one sentence only"
    # Hardening, pinning the exact properties the revision tournament
    # scored: plain printable ASCII only (no curly punctuation or
    # ellipsis character to muddy the first read), exactly one
    # terminal full stop and no other sentence-ending punctuation
    # anywhere, a fuller spoken length well inside the 140-character
    # gate (the dry short form scored mediocre in blind round 1), no
    # ambiguous abbreviations (dotted ones already fail the
    # one-sentence check above; these are the undotted forms), no
    # doubled punctuation, and no colon - the two exact times carry
    # the beats without a hinge.
    assert all(32 <= ord(ch) <= 126 for ch in text), "plain printable ASCII only"
    assert text.count(".") == 1, "exactly one terminal full stop"
    assert text.count("!") == 0, "no exclamation anywhere"
    assert text.count("?") == 0, "no question mark anywhere"
    assert 100 <= len(text) <= 125, len(text)
    words = [word.strip(",;:").lower() for word in text.split()]
    assert 18 <= len(words) <= 24, len(words)
    ambiguous = {"pls", "min", "mins", "approx", "etc", "mr", "mrs", "dr", "st", "vs"}
    assert not ambiguous.intersection(words), "no ambiguous abbreviations"
    assert ".." not in text, "no doubled punctuation"
    assert ",," not in text, "no doubled punctuation"
    assert "::" not in text, "no doubled punctuation"
    assert text.count(":") == 2, "only the two exact times carry colons"
    encoded = text.encode("utf-8", "strict")
    assert encoded.decode("utf-8", "strict") == text, "valid UTF-8 text"
    return text


def main():
    text = validate_entry(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print("wrote", path, len(text), "characters")


if __name__ == "__main__":
    main()
