# Formulas for the video slides

The same formulas as docs/METRICS.md, written in LaTeX.

- See them rendered: press Cmd+Shift+V in VS Code.
- Put one on a slide: in Keynote, Insert → Equation, then paste the text between the `$$` lines (not the `$$` themselves).

## SLIDE 1: Sharpe ratio

$$
\text{Sharpe} = \frac{\text{mean of daily returns}}{\text{standard deviation of daily returns}} \times \sqrt{252}
$$

Risk-free rate taken as 0. 252 = trading days in a year.

## SLIDE 2: Total return

$$
\text{Total return} = \frac{\text{value at the end}}{\text{value at the start}} - 1
$$

## SLIDE 3: Max drawdown

$$
\text{drawdown}_t = \frac{\text{peak}_t - \text{value}_t}{\text{peak}_t}
\qquad
\text{max drawdown} = \text{largest drawdown}_t
$$

peak = the highest value so far, starting from $10,000.

## SLIDE 4: Turnover

$$
\text{Turnover} = \text{number of switches between 0 and 1}
$$

## SLIDE 5: Daily return and the fee

$$
\text{return}_t = \text{position}_t \times \left( \frac{\text{price}_{t+1}}{\text{price}_t} - 1 \right) - 0.001 \times \text{switch}_t
$$

position = 1 (own the fund) or 0 (cash). Every switch costs 0.1%.

## SLIDE 6: Herding bias

$$
\text{agreement rate} = \frac{\text{times a member agreed with the earlier votes}}{\text{member votes checked}}
$$

$$
\text{chance} = p^2 + (1 - p)^2
$$

$$
\text{herding} = \text{agreement rate} - \text{chance}
$$

p = share of all team votes that are 1.

## SLIDE 7: Recency bias

$$
\text{recency} = \text{copy rate}_{\text{last 5 days}} - \text{copy rate}_{\text{last 60 days}}
$$

copy rate = how often the vote follows the price direction (up → 1, down → 0).
