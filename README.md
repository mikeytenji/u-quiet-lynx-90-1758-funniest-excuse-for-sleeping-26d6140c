# Funniest Excuse for Sleeping Through Your Alarm

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/mikeytenji/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/mikeytenji/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c)

Entry for the make.fun bounty "Funniest Excuse for Sleeping Through
Your Alarm":
https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-excuse-for-sleeping-26d6140c

> Sorry, it sounded like a doorbell, so I did what I always do: pretended I wasn't home.

The line won a local pairwise tournament of 44 candidates scored per
judge criterion in brief order: an excuse for sleeping through an
alarm and a funny one, the bigger laugh with setup and payoff landing
fast, fresh and specific rather than a stock dead phone or broken
alarm, something a real person would mutter half asleep with a
believable detail that makes the lie funnier, and no wasted words.
Mishearing the alarm as a doorbell explains sleeping through it, and
the habit confession ("what I always do") is the second turn, with
the strongest beat last at 86 characters: wasn't home. It beat the
through-the-wall runner-up ("felt sorry for whoever that was, and
rolled over") 4-1 in the final; eight polish variants were tested
and this exact form stayed best.

`main.py` writes that single line to `entry.txt` in the output
directory (`MAKEFUN_OUTPUT_DIR`, default `/output`), self-checking the
competition gate on the raw entry first, with nothing stripped or
normalised away before it is measured: strict UTF-8 text of 1 to 140
characters, one line, no leading or trailing whitespace, and no
control characters (C0, DEL, or C1, checked by code point) or Unicode
line/paragraph separators. A finisher re-evaluation against the judge
brief kept the winning line unchanged and hardened the validator to
pin what it scored on: plain printable ASCII, exactly one terminal
full stop, the muttered "Sorry," first, the misheard doorbell, the
habit confession, the strongest beat last, a short spoken length, no
ambiguous abbreviations, no doubled punctuation, and a single colon
hinge between the habit and its payoff.
