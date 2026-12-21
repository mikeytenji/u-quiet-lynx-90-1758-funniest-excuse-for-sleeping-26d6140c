#!/usr/bin/env python3
"""Funniest excuse for sleeping through your alarm - make.fun entry.

Design notes (final revision, chosen after blind round 2, scored per
judge criterion in brief order: an excuse for sleeping through an
alarm and a funny one; the bigger laugh with setup and payoff
landing fast; fresh and specific rather than a stock dead phone or
broken alarm; something a real person would mutter half asleep, with
a believable detail that makes the lie funnier; wastes no words):
- Field data drove this revision. The first entry, a dry 86-character
  doorbell line, scored 56.8 percent in blind round 1 (rank 1565 of
  5432). The countdown revision that replaced it, a fuller
  109-character three-beat scene, scored worse: 39.5 percent in blind
  round 2 (rank 2761 of 6120). The lesson read off both rounds is
  that in this field a short line built on one muttered half-asleep
  exchange beats a longer narrated scene: the joke should sound like
  something actually whispered at the alarm, not a story told about
  the morning afterwards.
- Two independent candidate pools were built on that lesson, in
  families neither earlier entry had touched (no doorbell, no
  countdown, no meeting or vote, no dream commute, no encore): pool A
  with 38 candidates and pool B with 34, each run as a local pairwise
  tournament per criterion. Pool A's winner was this shh-paradox line
  at 66 characters, ahead of a 70-character pants runner-up. Pool B's
  winner was a 72-character soon/noon wordplay line, ahead of a
  77-character asked-the-time runner-up.
- Cross-pool final: against soon/noon this line lost the first
  criterion (noon is hard proof of sleeping through) but won 3-1
  overall, taking the bigger laugh narrowly (a spoken paradox with
  the payoff as the last words beats a rhyme), the half-asleep
  mutter narrowly (whispering to the alarm is exactly the brief),
  and wastes-no-words at 66 against 72 characters, with freshness
  tied. The pants runner-up also placed above soon/noon but had
  already lost 1-3 to this line inside pool A.
- Against the two lines with field scores, judged locally per
  criterion: this line beat the proven doorbell entry 5-0, though
  honestly the bigger-laugh and half-asleep margins there were thin,
  and it beat the live countdown entry 4-1 including the bigger
  laugh, which is the decisive margin the replacement gate requires.
  So the live entry was replaced once more, with the shortest and
  most muttered of the three lines.
- The joke itself: half asleep, the speaker does not silence the
  alarm, argue with it, or negotiate for more time. They hush it, as
  if the alarm were a person making noise near someone sleeping,
  forgetting that the someone is them. The payoff, "you'll wake me",
  is the last thing in the line, inside the whispered quote, so the
  paradox lands as the final beat with no narration after it. The
  validator below pins those load-bearing properties mechanically -
  the apologetic opener, the half-asleep state named outright, the
  whisper, the alarm addressed directly, the hushed quote closing
  the line, a short spoken length, plain printable ASCII, and the
  absence of the saturated stock families - so no later polish can
  quietly trade one away.
"""

import os

ENTRY = "Sorry, half asleep I whispered to my alarm, 'Shh, you'll wake me.'"


def output_dir():
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isabs(out):
        out = os.path.join(bot_dir, out)
    return out


def validate_entry(text):
    # Competition gate, checked on the raw entry with nothing stripped
    # or normalised away first, so a padded line cannot slip through
    # by being cleaned up before it is measured: strict UTF-8 text of
    # 1 to 140 characters, one line, no leading or trailing
    # whitespace, and no control characters anywhere.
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
    encoded = text.encode("utf-8", "strict")
    assert encoded.decode("utf-8", "strict") == text, "valid UTF-8 text"
    # Brief shape pins: the properties the two-pool tournament and
    # the cross-pool final actually scored, checked mechanically so a
    # later edit cannot keep the surface shape while losing the joke.
    # The apologetic mutter first, the half-asleep state named
    # outright, the whisper, and the alarm addressed directly - in
    # that beat order, so the scene is set before the quote opens.
    assert text.startswith("Sorry,"), "half-asleep mutter first"
    assert "half asleep" in text, "the half-asleep state, named"
    assert "whispered" in text, "muttered, not narrated"
    assert "my alarm" in text, "the alarm, addressed directly"
    beat_sorry = text.index("Sorry,")
    beat_asleep = text.index("half asleep")
    beat_whisper = text.index("whispered")
    beat_alarm = text.index("my alarm")
    beat_hush = text.index("Shh,")
    beat_payoff = text.index("you'll wake me")
    assert beat_sorry < beat_asleep < beat_whisper < beat_alarm
    assert beat_alarm < beat_hush < beat_payoff, "payoff lands last"
    # The payoff is the final beat: the hushed quote closes the line
    # with nothing narrated after it, and the paradox words are the
    # last spoken words of the sentence.
    assert text.endswith("you'll wake me.'"), "payoff closes the line"
    assert text.count("'") == 3, "quote pair plus the contraction"
    assert text.count(".") == 1, "exactly one terminal full stop"
    assert text.count("!") == 0, "no exclamation anywhere"
    assert text.count("?") == 0, "no question mark anywhere"
    # Short spoken length: both field rounds said shorter and more
    # muttered beats fuller and more narrated in this field, so the
    # line is pinned to a tight band well inside the 140 gate.
    assert 60 <= len(text) <= 75, len(text)
    words = [word.strip(",;:.'").lower() for word in text.split()]
    assert 10 <= len(words) <= 14, len(words)
    # Plain printable ASCII only: no curly punctuation or ellipsis
    # character to muddy the first read of a whispered quote.
    assert all(32 <= ord(ch) <= 126 for ch in text), "plain printable ASCII only"
    assert ".." not in text, "no doubled punctuation"
    assert ",," not in text, "no doubled punctuation"
    assert "::" not in text, "no doubled punctuation"
    assert text.count(":") == 0, "no clock times, no hinge colon"
    ambiguous = {"pls", "min", "mins", "approx", "etc", "mr", "mrs", "dr", "st", "vs"}
    assert not ambiguous.intersection(words), "no ambiguous abbreviations"
    # None of the saturated stock families may creep back in: not
    # the doorbell mishearing of round 1, not the countdown scene of
    # round 2, and none of the brief's stock dead phone, broken
    # alarm, or snooze material.
    lowered = text.lower()
    for stock in ("doorbell", "countdown", "counted down", "snooze",
                  "dead phone", "broken alarm", "battery died",
                  "did not go off", "didn't go off"):
        assert stock not in lowered, stock
    # No filler hinge words padding the setup before the payoff.
    assert "because" not in words and "basically" not in words
    assert "literally" not in words and "just" not in words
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
