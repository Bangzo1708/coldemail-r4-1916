"""Cold-email subject-line formula entry.

Three candidate formulas were drafted for this entry:

A. Trigger + metric:
   "[Name], saw [Company] [trigger] - idea to lift [metric]"
   Example: "Priya, saw Loopwork hired 12 SDRs - idea to lift SDR reply rate"
   The trigger proves the sender did homework, the metric names the
   outcome the recipient cares about, and the four slots refill for any
   recipient, company, event, or offer without rewriting the line.

B. Competitor proof:
   "[Competitor] cut [pain] by [number] - could [Company] too?"
   Example: "Ramp cut invoice chasing by 31% - could Northwind too?"
   Specific and curiosity-driven, but an unverifiable percentage claim
   can read as spam to a busy stranger, and it only fits senders who
   have a named competitor result to cite.

C. Observed leak:
   "[Name], your [page] loses [audience] at [step] - fix inside"
   Example: "Daniel, your pricing page loses mobile buyers at checkout
   - fix inside"
   Concrete pain, but "fix inside" is a gimmick, and the formula only
   works for website offers, so it is the least reusable of the three.

Candidate A wins: it is the most reusable, the example reads like a
real subject line a busy person would open (personal name, a timely
hiring trigger, a clear benefit), and it avoids worn-out openers such
as "Quick question" or "Following up".
"""

import os

FORMULA = "[Name], saw [Company] [trigger] \u2014 idea to lift [metric]"
# The metric names the new hires' own number, so the trigger and the
# promised outcome visibly belong to the same team.
EXAMPLE = "Priya, saw Loopwork hired 12 SDRs \u2014 idea to lift SDR reply rate"

ENTRY = "Formula: " + FORMULA + "\nExample: " + EXAMPLE


def main():
    # Gate checks: 1-280 characters and fewer than 40 words in total.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    assert ENTRY.strip(), "entry must not be only white space"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
