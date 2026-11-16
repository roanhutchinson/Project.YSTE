# Two control deciders: always own the fund, or always hold cash.

def always_buy(past_prices):
    """Always owns the fund (buy and hold)."""
    return 1


def always_hold_cash(past_prices):
    """Never buys. Always holds cash."""
    return 0


if __name__ == "__main__":
    print(always_buy([1, 2, 3]))
    print(always_hold_cash([1, 2, 3]))
