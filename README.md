# Agents vs. Analysts

A Stripe Young Scientist & Technology Exhibition 2027 project.

## The question

Can AI trading agents beat simple rules?

I test two kinds of AI agent on three stock market funds: SPY (the 500 biggest US companies), QQQ (the 100 biggest tech-heavy US companies) and EFA (big companies in Europe, Japan and other countries).

- **A single AI agent** that looks at past prices and decides: own the fund, or hold cash.
- **A team of 4 AI agents** with different jobs (analyst, risk manager, contrarian and portfolio manager) that discuss and then decide.

I compare them with simple methods that need no AI:

- **Buy and hold:** buy the fund and never sell.
- **A moving-average rule:** own the fund when the 50-day average price is above the 200-day average, otherwise hold cash.
- **A random decider:** a coin flip, to check the AI is doing better than luck.

I also measure two human-like mistakes in the AI: **recency bias** (copying the last few days) and **herding** (copying each other).

## How the test is kept fair

- The rules of the experiment are written in [docs/PROTOCOL.md](docs/PROTOCOL.md) and saved on GitHub **before** any AI is run. The date on GitHub proves it.
- A decider only ever sees prices up to the day it decides. A "look-ahead alarm" stops the program if it ever sees the future.
- One time window is kept back and only tested at the very end, like a final exam.
- Every use of AI to help build this project is written down in [AI_USE_LOG.md](AI_USE_LOG.md).

## Progress

| Part | Status |
|---|---|
| Download 20 years of SPY prices (2005-2024) | Done |
| Download QQQ and EFA prices | To do |
| Chart of the prices | Done |
| Moving-average rule (baseline agent) | Done, switching to 50 and 200 days |
| Experiment rules (PROTOCOL.md) | In progress |
| Backtest engine and look-ahead alarm | Next |
| Scores (Sharpe ratio, max drawdown and others) | To do |
| AI agents | To do |
| Full run and statistics | To do |

The full plan with dates is in [docs/ROADMAP.md](docs/ROADMAP.md).

## Folders

- `Data/` - the price data (`SPY.csv`, and later `QQQ.csv` and `EFA.csv`)
- `Src/` - the Python code
- `Results/` - charts and tables
- `docs/` - the project brief, the experiment rules, the score formulas and the roadmap
- `locked/` - frozen files that are never changed
- `Papers/` - reading and reference papers

## How to run it

You need Python 3.9 or newer.

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python Src/get_data.py         # downloads the prices to Data/SPY.csv
python Src/plot_prices.py      # draws Results/spy_prices.png
python Src/baseline_agent.py   # shows the moving-average rule's decision on 5 dates
```

Note: `get_data.py` downloads the prices again, and Yahoo Finance can change old prices slightly. The copy of `Data/SPY.csv` in this project is the one used for all results.
