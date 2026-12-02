# Three control deciders: always own the fund, or always hold cash.
# python Src/simple_deciders.py
# own fund: 1, own cash:0

def always_buy(past_prices):
    """Always owns the fund (buy and hold)."""
    return 1


def always_hold_cash(past_prices):
    """Never buys. Always holds cash."""
    return 0

def cheating_decider(past_prices):
    """It cheats on purpose""" 
    today = past_prices[-1]
    tomorrow = past_prices[len(past_prices)]
    if tomorrow > today:
        return 1
    else:
        return 0



if __name__ == "__main__":
    print(always_buy([1, 2, 3]))
    print(always_hold_cash([1, 2, 3]))
    print(cheating_decider([1,2,3]))
    print(cheating_decider([1,2,3,4,5,6]))
