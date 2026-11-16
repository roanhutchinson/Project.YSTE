# Project Brief: Agents vs. Analysts

The short version of the whole project: Agents vs. Analysts (YSTE 2027)

The question: Do Multi-Agent AI Systems Reduce Behavioural Bias in Automated Investment Decisions?

The 3 funds:

SPY: 500 biggest US companies
QQQ: 100 biggest tech-heavy US companies
EFA: big companies in Europe, Japan and other countries
I picked funds, not single companies, so i am/the agents are not picking winners with hindsight.

The 5 deciders being compared:
Buy and hold: buys on day 1 and never sells.
Baseline rule: the 50/200-day moving-average rule (baseline_agent.py).
Random decider: a coin flip, to check the AI beats luck.
Single AI agent: one AI looks at past prices and decides.
Team of 4 AIs: an analyst, a risk manager, a contrarian and a portfolio manager discuss in that order. The portfolio manager makes the final call.

How the test works:
Windows: 6-month test windows from 2006 to 2024, which gives 38 per fund.
Final exam: both of the windows in 2024 are kept back and only run at the very end (as the test).
Decisions: every decider decides once a week.
Fee: each switch between the fund and cash costs 0.1%.

What the AI can see:
the last 120 days of prices, without real dates ("Day 1, Day 2…")
no fund names ("a fund")
what it currently holds
Model: claude-sonnet-5-5 for every AI run.
Repeats: each AI run happens 3 times.

How it's scored:
Main score: the Sharpe ratio => return compared with risk.
Also reported: total return, max drawdown (the biggest drop), turnover, and two human-like mistakes:
recency bias: copying the last few days
herding: the team copying each other
Main test: the Wilcoxon signed-rank test compares deciders window by window, to see if the differences are real or just luck.

How it's kept fair:
The rules are written in PROTOCOL.md and saved on GitHub before any AI runs. Date proves it.
Look-ahead alarm stops the program if a decider ever sees the future.
All AI help is logged in AI_USE_LOG.md.
Budget: at most €400 on the AI. The full run is estimated at about €300.