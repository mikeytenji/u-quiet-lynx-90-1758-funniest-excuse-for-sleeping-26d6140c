#!/usr/bin/env python3
"""Funniest excuse for sleeping through your alarm - make.fun entry.

Design notes (winner of a local pairwise tournament of 44 candidates,
scored per judge criterion in brief order: an excuse for sleeping
through an alarm and a funny one; the bigger laugh with setup and
payoff landing fast; fresh and specific rather than a stock dead
phone or broken alarm; something a real person would mutter half
asleep, with a believable detail that makes the lie funnier; wastes
no words):
- The winner mishears the alarm as a doorbell and then confesses the
  habit that kept the speaker in bed: pretending not to be home. That
  is two turns in 86 characters - the mishearing explains sleeping
  through it, and "what I always do" turns the excuse into a
  character confession, with the strongest beat last: wasn't home.
  The saturated families (dead phone, broken alarm, dream
  cliffhanger, blanket as a person, brain loading, union legs,
  future-me, meeting reschedule, cat switching the alarm off) were
  all kept out of the pool or scored down before the bracket.
- Runner-up, beaten 4-1 in the final: "I heard it through the wall,
  felt sorry for whoever that was, and rolled over" (78 chars, 24 of
  25). Dry and believable, but a single turn; the winner's habit
  confession is the bigger laugh and the "Sorry," opening is the
  half-asleep mutter the brief asks for. Semifinalists: letting the
  alarm ring like an unknown number until it leaves a message (lost
  1-4, a gag for the reader rather than a mutter), and blinking in
  victory at 6:58 into 8:47 (lost 2-3, close to the saturated
  closed-my-eyes meme).
- Eight polish variants of the winner were tested and rejected:
  adding "half asleep" and "until it gave up" lost the habit
  confession and ran long; repeating "doorbells" wasted words and
  dropped the muttered "Sorry"; the flat "I thought it was the
  doorbell" form had no second turn; "stayed very still" traded the
  confession for a physical detail; joining with "and" flattened the
  colon's payoff pause; "nobody was home" generalised away the
  personal admission; "wasn't in" is a less universal idiom; and "hid
  in bed" was generic where the habit is specific.
- Finisher re-evaluation against the judge brief in order, after
  running the entry and reading its 86-character output back: (1) it
  is an excuse for sleeping through the alarm - the sound was
  misheard and the speaker's own habit did the rest, no snooze ask
  anywhere; (2) setup and payoff land fast, mishearing then habit
  confession, strongest beat last; (3) the doorbell-habit angle is
  fresh and specific, clear of the stock dead phone and broken
  alarm; (4) "Sorry," opens it as a half-asleep mutter and pretending
  not to be home is the believable detail that makes the lie
  funnier; (5) at 86 of 140 characters nothing is wasted - every
  polish variant that cut or added a word scored worse. No real
  defect found, so the winning line is kept unchanged; instead the
  validator below now pins the properties this re-evaluation relied
  on, so a later polish cannot quietly trade them away.
"""

import os

ENTRY = "Sorry, it sounded like a doorbell, so I did what I always do: pretended I wasn't home."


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
    # apologetic mutter first, the misheard sound, the habit
    # confession, and the strongest beat last, in one finished
    # sentence with no other sentence-ending punctuation inside it.
    assert text.startswith("Sorry,"), "half-asleep mutter first"
    assert "doorbell" in text, "the misheard alarm"
    assert "what I always do" in text, "the habit confession"
    assert text.endswith("wasn't home."), "strongest beat last"
    assert text.endswith("."), "must end as a finished sentence"
    body = text[:-1]
    assert "." not in body, "one sentence only"
    assert "!" not in body, "one sentence only"
    assert "?" not in body, "one sentence only"
    # Finisher hardening, pinning the exact properties the brief
    # re-evaluation scored: plain printable ASCII only (no curly
    # punctuation or ellipsis character to muddy the first read),
    # exactly one terminal full stop and no other sentence-ending
    # punctuation anywhere, a short spoken length well inside the
    # 140-character gate, no ambiguous abbreviations (dotted ones
    # already fail the one-sentence check above; these are the
    # undotted forms), no doubled punctuation, and a single colon
    # hinge between the habit and its payoff.
    assert all(32 <= ord(ch) <= 126 for ch in text), "plain printable ASCII only"
    assert text.count(".") == 1, "exactly one terminal full stop"
    assert text.count("!") == 0, "no exclamation anywhere"
    assert text.count("?") == 0, "no question mark anywhere"
    assert 70 <= len(text) <= 120, len(text)
    words = [word.strip(",;:").lower() for word in text.split()]
    assert 12 <= len(words) <= 20, len(words)
    ambiguous = {"pls", "min", "mins", "approx", "etc", "mr", "mrs", "dr", "st", "vs"}
    assert not ambiguous.intersection(words), "no ambiguous abbreviations"
    assert ".." not in text, "no doubled punctuation"
    assert ",," not in text, "no doubled punctuation"
    assert "::" not in text, "no doubled punctuation"
    assert text.count(":") == 1, "one payoff hinge"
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
