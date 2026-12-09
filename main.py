#!/usr/bin/env python3
"""One-line call: the lowest SOL/USD print of the 24 hours ending 14:10 UTC.

Prints a single line: the predicted low first, then the evidence that
earns it. Every anchor below is a Coinbase SOL-USD hourly candle pulled
and verified on 2026-12-09 at 12:16 UTC, inside the competition window
that opened 2026-12-08 at 14:10 UTC.
"""

# Verified hourly prints inside the window (Coinbase SOL-USD).
FLUSH_HIGH = 60.14        # 14:00 UTC, 8 Dec: top of the opening flush
WINDOW_LOW = 58.54        # 15:00 UTC, 8 Dec: the window's lowest print
RETEST_LOW = 58.56        # 16:00 UTC, 8 Dec: retest, held above the low
OVERNIGHT_PROBE = 58.85   # 03:00 UTC, 9 Dec: closest probe since the low
RECLAIMED_HIGH = 61.22    # 10:00 UTC, 9 Dec: high of the recovery leg

# The call: with under two hours left and price back above $60, nothing
# remains but one thin-book stop-hunt under the printed low.
SWEEP_UNDER = 0.13
CALL = round(WINDOW_LOW - SWEEP_UNDER, 2)

# Falsification line: an hourly close under this level kills the call.
WRONG_UNDER = 58.00


def build_line() -> str:
    # The retest stopped this many cents above the low: the defence, in
    # one number, is why the call only budgets a shallow sweep under it.
    retest_gap_cents = round((RETEST_LOW - WINDOW_LOW) * 100)
    assert CALL < WINDOW_LOW, "the call must sit under the printed low"
    return (
        f"${CALL:.2f}, SOL/USD's lowest print of the 24 hours to 14:10 UTC. "
        f"The flush finished in the window's first hour - ${FLUSH_HIGH:.2f} "
        f"to ${WINDOW_LOW:.2f} by 15:00 UTC - the retest an hour later held "
        f"at ${RETEST_LOW:.2f}, {retest_gap_cents} cents shy, overnight "
        f"probes stalled at ${OVERNIGHT_PROBE:.2f}, and price has since "
        f"reclaimed ${RECLAIMED_HIGH:.2f}. All that is left is one final "
        f"stop-hunt, ${SWEEP_UNDER:.2f} under the print. Wrong on any "
        f"hourly close under ${WRONG_UNDER:.2f}."
    )


if __name__ == "__main__":
    print(build_line())
