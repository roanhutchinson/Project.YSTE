# DONE

- Project set up: folders, git, GitHub, .venv, CLAUDE.md rules for Claude.
- 20 years of SPY prices downloaded (2005-2024), 5033 days. 3 prices checked against Yahoo.
- Price chart made.
- Baseline rule works: own SPY when the 50-day average is above the 200-day, else cash. Tested on 6 dates.
- Research question and project brief written.
- README, requirements.txt, docs folder, locked folder.
- All 16 experiment decisions made and written in docs/PROTOCOL.md, with my reasons. Committed to GitHub on 16 Nov, before any AI has been run.
- Score formulas written in docs/METRICS.md (Sharpe, total return, max drawdown, turnover).
- Backtest engine built today (Src/backtest_engine.py). It replays a window day by day, asks the decider every 5 trading days, charges 0.1% per switch. Tested on 2 windows, numbers make sense.
- Every bit of AI help is logged in AI_USE_LOG.md.

# DOING

- Writing the always_buy and always_hold_cash deciders myself.
- Downloading QQQ and EFA prices and checking them against Yahoo.
- Locking the 3 price files so they can't change.
- Filling in the "What I checked" lines in AI_USE_LOG.md.
- Explaining the code in my own words in THINGS_I_UNDERSTAND.md.

# NEXT

- Look-ahead alarm: stops the program if a decider ever sees a future price. Then a cheating decider to prove the alarm works.
- Scores: metrics.py (Sharpe, max drawdown, turnover, recency bias, herding). I still have to write the recency and herding formulas.
- Baseline vs buy-and-hold chart for 2008-09.
- Random decider (coin flip).
- Then the AI agents: single agent first, then the team of 4. Need the API key before this.
- Progress video by 5 Dec.

# PROBLEMS

- No API key yet. Need an adult to set it up. Nothing with AI can run until then.
- .venv is on Python 3.9. The AI package won't install on it. Needs a rebuild on Python 3.15.
- Budget: max 400 euro on AI. Full run guessed at about 300 euro, could be half or double. Won't know until a small test run.
- Behind the roadmap a bit. Sections 1-3 were due 15 Nov, finished 16 Nov. Engine was due 22 Nov, done early, so about even.
- Claude has written a lot of the code so far. I'm catching up by writing the small functions myself and being able to explain every file in my own words. I can understand it after it has been written.
- Fallback if short on time: run SPY only first, add QQQ and EFA after.

# NEXT ITERATION
- 0,1 changes to you know what