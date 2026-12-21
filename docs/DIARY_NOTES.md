# Diary notes: the facts, by date

Made by Claude from git and AI_USE_LOG.md, so you can catch up your `diary` file.
Write each entry in your own words. For each date, add what the facts can't show:
how it went, what was hard, why you decided what you did, what you learned.

The handbook's diary headings (page 46): Getting started, Planning, Investigation, Results,
Problem solving, What I learned, Preparing for the exhibition, Conclusion.

## October

- **6 Oct:** Made the GitHub repository.
- **11 Oct:** Set up the project rules for Claude (CLAUDE.md) and the Python tools. Downloaded 20 years of SPY prices (2005 to 2024).
- **12 Oct:** First price chart. First version of the baseline rule (20-day vs 50-day averages). First to-do list.
- **14 Oct:** First commit to GitHub ("Day 1").
- **15-16 Oct:** Rewrote the to-do list as short, simple steps.
- **21 Oct:** (you have an entry) Progress summary and an evening plan.
- **23 Oct:** (you have an entry) Your paper guesses matched the baseline agent.

## November

- **2 Nov:** Lost midterm week. Re-planned the rest of the project into your calendar.
- **6 Nov:** Made the roadmap of milestones (docs/ROADMAP.md).
- **13-14 Nov:** Improved the baseline. Planned how the 4 team AIs will talk to each other.
- **15 Nov:** README, requirements, docs folder. Made all 16 experiment decisions in PROTOCOL.md. You disagreed with Claude's suggestion 4 times: 3 funds instead of SPY only, 120 past days instead of 60, 6-month windows instead of 1-year, 50/200-day averages instead of 20/50.
- **16 Nov:** Committed PROTOCOL.md before running any AI. Backtest engine built. You downloaded QQQ and EFA and checked them against Yahoo. You wrote always_buy and always_hold_cash. Locked the price files. Explained baseline_agent.py line by line. Felt burnt out by the evening.
- **19 Nov:** Checked that always_buy gives exactly the same result as buying and holding.
- **21 Nov:** Baseline run on all 108 test windows. Rebuilt Python on 3.15. ask_agent.py with a free dry-run mode. You wrote and froze the single-agent instructions. Decided the AI rules: no back-up model, stop on any error.
- **24 Nov:** Worked out how to get an API key and set up the Console.
- **30 Nov:** Added the "Understanding checks" to TODO.md.

## December

- **2 Dec:** Look-ahead alarm built. You wrote a cheating decider, and the alarm caught it. Sharpe ratio and max drawdown. 2005 effort test: you chose medium. You wrote the recency and herding formulas. Planned the video.
- **5-6 Dec:** Formula slides and video script. Uploaded the progress video.
- **10 Dec:** Random decider (the coin-flip control). You filled in the details of your recency and herding formulas. Started the team instructions.
- **11 Dec:** Found a bug: the code said "low" effort but you had chosen medium. Fixed it before any real run. First real AI run: the single agent on 3 windows, €0.90. The internet dropped halfway; the run stopped safely and was restarted. All 3 repeats gave identical decisions. Cost estimate for the full run: about €188.
- **16 Dec:** Found that .gitignore had been emptied, which could have leaked the API key to GitHub. Fixed it. Made the week plan.
- **19 Dec:** Read the handbook: the poster is A0 landscape, printed yourself, no logos. Budget was only about €82, so you decided on 1 repeat. Saved 2 weeks of work to GitHub.
- **20 Dec:** You wrote turnover() and fixed 2 bugs in it from hints. You filled in the 5 blanks in team_decide() and froze the team instructions. Team test on 3 SPY windows: €1.26; the portfolio manager voted with the majority every time. You changed PROTOCOL to 1 repeat (budget) and committed that before the full run. Full run: single agent and team on all 108 windows, 13,770 AI calls, €56.33 in total. Two calls hit the 4,000-token limit; the run stopped as PROTOCOL #17 says, and those 2 windows were redone. First results: the baseline rule beat both AIs on the Sharpe ratio (p < 0.05); team vs single agent was not a real difference (p = 0.16). The 2024 windows are not run yet.
- **21 Dec:** A table and a chart for each score (Results/by_score/). The team herds: it agrees with earlier votes about 11 points more than chance, on every fund. The AIs switch about 4.5 times a window, the baseline 1.3 times. You asked whether the stats task was done: the code is, the maths teacher check isn't.
