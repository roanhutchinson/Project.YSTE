# Metrics: the exact formulas for each score

These formulas are fixed before any results are seen. They are not changed afterwards.

## Words used below

- **Price:** a fund's adjusted close on a trading day (SPY, QQQ or EFA), from the `Data/` folder.
- **Position:** the decision for a day. 1 means own the fund. 0 means hold cash.
- **Switch:** a day where the position is different from the day before.
- **Daily return:** how much the money changes in one day, as a fraction. 0.01 means +1%.
- **Value:** how much money the strategy has. Every window starts with $10,000.

## Daily return of a strategy

For each day `t` in a window:

    return_t = position_t * (price_(t+1) / price_t - 1) - fee * switch_t

- `position_t` is decided using only prices up to and including day `t`.
- It earns the **next** day's change in price, from day `t` to day `t+1`.
- `switch_t` is 1 if `position_t` is different from `position_(t-1)`, and 0 if not.
- `fee` is the trading fee in docs/PROTOCOL.md.
- Every window starts in cash. So buying on the first day counts as a switch and pays the fee.
- Cash earns nothing.

## Total return

    total return = value at the end / value at the start - 1

## Sharpe ratio (yearly)

    Sharpe = mean(daily returns) / standard deviation(daily returns) * sqrt(252)

- Uses all daily returns in the window.
- Standard deviation is the sample standard deviation.
- The risk-free rate is taken as 0.
- If the standard deviation is 0 (for example, the strategy holds cash the whole time), the Sharpe ratio is reported as 0.

## Max drawdown

The biggest drop in value from a high point, before a new high point is reached.

    peak_t     = the highest value from the start of the window up to day t
    drawdown_t = (peak_t - value_t) / peak_t
    max drawdown = the largest drawdown_t in the window

The starting $10,000 counts as the first high point. So a strategy that only ever falls below $10,000 still has a drawdown.

It is a number from 0 to 1. 0.25 means the strategy lost 25% from its best point at some stage.

## Turnover

    turnover = the number of switches in the window

The first buy (from cash at the start) counts as a switch.

## Recency bias

(Roan writes this in Section 5. In words first, then as a formula.)

## Herding bias

(Roan writes this in Section 5. In words first, then as a formula.)
