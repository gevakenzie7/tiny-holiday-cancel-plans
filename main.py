"""A tiny invented holiday for today, for the make.fun bounty.

Mechanism memo (ATM section 14): brief criteria in order are charm
and originality first, then a memorable name, then a celebration
you could actually do today, then no filler, all inside 140
characters. The canonical tiny-holiday scene is a small everyday
relief elevated into a named ritual. Victim: the one plan that gets
cancelled. Visible consequence: the evening is reclaimed. Closer:
the celebration is doing nothing, which is the joke and the ritual.

Ten variants of the one mechanism, self-judged by the brief order:
1. National Cancel Plans Day: text one plan 'so sorry, rain
   check?', then stay home and celebrate by doing nothing.
   (chosen: most relatable relief, name is instantly memorable,
   doable today in one text, no filler)
2. Leftovers Day: eat yesterday's dinner standing at the open
   fridge, in your best clothes, like it was planned.
3. First Sip Day: drink your first tea by the window, no phone
   until the cup is empty.
4. Almost Tuesday Day: celebrate surviving Monday by going to bed
   embarrassingly early.
5. Sock Drawer Amnesty: forgive every missing sock and wear the
   odd pair on purpose.
6. Compliment a Stranger Day: tell one stranger one true nice
   thing, then walk away before it gets weird.
7. Unfinished Business Day: finish the smallest thing on your
   list and take the rest of the day off from guilt.
8. Nap With Intent Day: set an alarm for twenty minutes and nap
   like it is on the calendar, because it is.
9. Text Your Mum First Day: message her before she has to ask if
   you are alive.
10. Second Breakfast Day: eat breakfast again at eleven and call
    the first one a rehearsal.

Two-layer gate: sub-40 test passes (concrete plan cancelled,
visible consequence the evening at home); full canonical mechanism
present (named ritual plus one doable celebration). No decorative
numbers. 112 of 140 characters: name plus ritual fills the budget
the format asks for.
"""

import os

LINE = (
    'National Cancel Plans Day: text one plan "so sorry, rain '
    'check?", then stay home and celebrate by doing nothing.'
)


def main():
    assert 1 <= len(LINE) <= 140, "entry must fit the 140-character cap"
    assert LINE.startswith("National Cancel Plans Day:"), "name first"
    assert LINE.endswith("doing nothing."), "ritual lands last"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
