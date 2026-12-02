# The look-ahead alarm: stops the program if a decider is ever shown, or asks for, a price from the future.

class LookAheadError(Exception):
    """A decider saw, or tried to see, a price after the decision day."""


class PastPrices(list):
    """A normal list of prices, except that asking for a day after today sounds the alarm."""

    def __getitem__(self, position):
        if isinstance(position, int) and position >= len(self):
            raise LookAheadError(
                f"LOOK-AHEAD ALARM: the decider asked for price number {position}, "
                f"but today is price number {len(self) - 1}. That is a price from the future."
            )
        return super().__getitem__(position)


def check_no_future(past_prices, all_prices, today):
    """Engine self-check: the last price handed to the decider must be today's price, not a later one."""
    if len(past_prices) != today + 1 or past_prices[-1] != all_prices[today]:
        raise LookAheadError(
            f"LOOK-AHEAD ALARM: the engine was about to show {len(past_prices)} prices on day {today}, "
            f"but only {today + 1} prices exist up to today."
        )
