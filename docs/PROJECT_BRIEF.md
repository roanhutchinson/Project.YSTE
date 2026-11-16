# Project Brief: Agents vs. Analysts

The short version of the whole project: Agents vs. Analysts (YSTE 2027)

The question: can AI trading agents beat simple rules at deciding whether to own a stock market fund or hold cash?

The 3 funds:

SPY: the 500 biggest US companies
QQQ: the 100 biggest tech-heavy US companies
EFA: big companies in Europe, Japan and other countries
Funds, not single companies, so you're not picking winners with hindsight.
The 5 deciders being compared:

Buy and hold: buys on day 1 and never sells.
Baseline rule: the 50/200-day moving-average rule (baseline_agent.py).
Random decider: a coin flip, to check the AI beats luck.
Single AI agent: one AI looks at past prices and decides.
Team of 4 AIs: an analyst, a risk manager, a contrarian and a portfolio manager discuss in that order. The portfolio manager makes the final call.
How the test works:

Windows: 6-month test windows from 2006 to 2024, which gives 38 per fund.
Final exam: both 2024 windows are kept back and only run at the very end.
Decisions: every decider decides once a week.
Fee: each switch between the fund and cash costs 0.1%.
What the AI sees:
the last 120 days of prices, with no real dates ("Day 1, Day 2…")
no fund names ("a fund")
what it currently holds
Model: claude-sonnet-5-5 for every AI run.
Repeats: each AI run happens 3 times.
How it's scored:

Main score: the Sharpe ratio, meaning return compared with risk.
Also reported: total return, max drawdown (the biggest drop), turnover, and two human-like mistakes:
recency bias: copying the last few days
herding: the team copying each other
Main test: the Wilcoxon signed-rank test compares deciders window by window, to see if the differences are real or just luck.
How it's kept fair:

The rules are written in PROTOCOL.md and saved on GitHub before any AI runs. The date proves it.
A "look-ahead alarm" stops the program if a decider ever sees the future.
All AI help is logged in AI_USE_LOG.md.
Budget: at most €400 on the AI. The full run is estimated at about €300.