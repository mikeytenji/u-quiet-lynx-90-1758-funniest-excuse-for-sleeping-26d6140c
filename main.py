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

Finisher re-evaluation (second session, before the deadline): the
line was re-judged criterion by criterion against the field data -
the doorbell entry at 56.8 percent (1565 of 5432) and the countdown
entry at 39.5 percent (2761 of 6120). On the first criterion it is
an excuse for sleeping through the alarm, if a sly one: the alarm
was ringing and the speaker, half asleep, hushed it instead of
waking, which is the oversleep confessed in the act itself. On the
second, the bigger laugh lands fast because the paradox is the last
beat and nothing follows it. On the third it is fresh and specific:
hushing the alarm like a person near a sleeper is not the stock dead
phone or broken alarm. On the fourth it is exactly a half-asleep
mutter, whispered, with the believable detail that the speaker
forgot the sleeper was them. On the fifth it wastes no words at 66
characters and 12 words. No fatal defect was found, so the line is
kept verbatim. Honestly, against the proven doorbell entry the
bigger-laugh and half-asleep margins were thin - the doorbell line
was also dry and muttered - so this is a judged edge, not a rout;
the decisive comparison is against the live countdown entry, which
it beat 4-1 including the bigger laugh. The finisher pass therefore
changed no words and instead pinned the winning shape harder in the
validator: exact word count, each beat occurring once, the quoted
dialogue balanced and closing the line, one sentence only, the
payoff as the final words, no digits and so no clock-time or
countdown scaffolding, and no filler words.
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
    # Finisher pins: the exact winning shape, guarded mechanically.
    # Twelve words, no word repeated, so no beat is padded or echoed
    # and the wastes-no-words margin over the 72-character runner-up
    # cannot be spent on a later edit.
    assert len(words) == 12, len(words)
    assert len(set(words)) == len(words), "no repeated word"
    assert len(text) == 66, len(text)
    # Every load-bearing beat occurs exactly once, in the exact
    # phrasing that was scored: the apology, the half-asleep speaker,
    # the whisper aimed at the alarm, the hush, and the payoff.
    for beat in ("Sorry,", "half asleep I", "whispered to my alarm,",
                 "Shh,", "you'll wake me"):
        assert text.count(beat) == 1, beat
    # The dialogue is balanced and self-contained: one opening quote
    # directly before the hush, the contraction apostrophe inside the
    # payoff, and one closing quote as the final character, with the
    # quoted words exactly the hush plus the paradox and nothing else.
    quote_open = text.index("'Shh,")
    quote_close = len(text) - 1
    assert text[quote_close] == "'", "closing quote is the last character"
    assert text[quote_open + 1:quote_close] == "Shh, you'll wake me."
    assert text[:quote_open].endswith("my alarm, "), "quote follows the alarm"
    apostrophes = [i for i, ch in enumerate(text) if ch == "'"]
    assert apostrophes[0] == quote_open, "first apostrophe opens the quote"
    assert apostrophes[-1] == quote_close, "last apostrophe closes the quote"
    assert quote_open < text.index("you'll") < quote_close
    # One sentence only: the single full stop sits immediately before
    # the closing quote, three commas carry the whole rhythm, and no
    # other sentence terminator or hinge punctuation appears.
    assert text.index(".") == len(text) - 2, "full stop ends the sentence"
    assert text.count(",") == 3, "three commas, no more"
    for mark in (";", "(", ")", chr(34)):
        assert mark not in text, mark
    # The payoff is literally the final words of the line, starting
    # in the last quarter so setup cannot swell ahead of it.
    assert words[-3:] == ["you'll", "wake", "me"], words[-3:]
    assert words[-1] == "me", "payoff word last"
    assert beat_payoff * 4 >= len(text) * 3, "payoff in the last quarter"
    assert beat_hush > len(text) // 2, "hush after the midpoint"
    # No digits anywhere: no clock time, no countdown arithmetic, no
    # exact-time scaffolding of the kind round 2 punished.
    assert not any(ch.isdigit() for ch in text), "no digits, no clock times"
    # No filler or hedging words softening the mutter.
    filler = {"really", "actually", "somehow", "accidentally", "maybe",
              "probably", "thing", "stuff", "very", "quite", "well"}
    assert not filler.intersection(words), "no filler words"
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
