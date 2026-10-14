# YSTE To-Do

## ✅ Done
- Project folder set up (Data, Src, Results, Papers)
- CLAUDE.md created
- .venv set up with pandas, yfinance, matplotlib
- get_data.py written and Data/SPY.csv downloaded
- .gitignore renamed (space removed) so .venv is ignored

## 🔲 Up next (do these in order)
- [ ] Write Src/plot_prices.py — load Data/SPY.csv and save a line chart of the closing price to Results/spy_prices.png.
- [ ] Write Src/baseline_agent.py — one function decide(past_prices) that returns 1 if the 20-day moving average is above the 50-day moving average, else 0. Test it on 5 dates and print the results.
- [ ] Write Src/backtest_engine.py — a function run_backtest(prices, decide, start, end, cost=0.001, start_cash=10000) that replays history day by day, only shows the decider past data, earns the NEXT day's return, and charges a fee on every position change. Run it on 2008-01-01 to 2009-12-31 with the baseline and with buy-and-hold. Print final portfolio value and number of trades for each.
- [ ] Add a safety check to backtest_engine.py that throws a clear error if the decider is ever given future prices (look-ahead defence).
- [ ] Write Src/test_cheating.py that proves the look-ahead defence works.
- [ ] Write Src/metrics.py with three functions: sharpe(results), max_drawdown(results), turnover(results).
- [ ] Write Src/compare_results.py that runs baseline vs buy-and-hold over 2008-2009, prints a results table, and saves a chart to Results/2008_baseline_vs_hold.png.

## 📝 My own jobs (any order, no code)
- [ ] Write down your research question: what are you trying to find out using the SPY data?
- [ ] Check 2–3 prices in Data/SPY.csv against Yahoo Finance's "Adj Close" column
- [ ] Write in THINGS_I_UNDERSTAND.md what get_data.py does, in your own words
- [ ] Fill in every "What I checked" line in AI_USE_LOG.md

## 🔒 Locked (do not touch)
- Nothing locked yet.

## 📋 Manual checks (Roan does these himself)
After baseline_agent.py: predict 1 or 0 for each of the 5 test dates on paper before running.
After backtest_engine.py: buy-and-hold over 2008–09 should finish BELOW $10,000. Any result showing a big profit means future data leaked in — stop and investigate.
After metrics.py: ask Claude Code to explain line by line why Sharpe is multiplied by √252.
After compare_results.py: open the chart and find the worst point for buy-and-hold. Write 2 sentences in THINGS_I_UNDERSTAND.md about which arm did better and why.
