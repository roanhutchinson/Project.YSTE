*Video Plan*
Brief Guidelines: Ill aim for 2:40. Use basic language. Be Clear and brief. Use mic from headphones in tyest to see how much better the quality is. MP4 format. Submit through link in email. 

Video
Intro (30s):
- Title
- Research Qusetion
- Why I chose this project
- On screen: me on camera, then the title slide or README on GitHub
- Facts I can use: "Agents vs. Analysts". Can AI trading agents (one AI on its own, and a team of 4) beat a simple rule? Tested on SPY, QQQ and EFA, 2006 to 2023, 108 half-year windows.

Metrics (40s):
- Explain how I score how well they'll do. Explain what they mean. 
- Why I chose them.
- On screen: docs/METRICS.md, then `python Src/test_metrics.py` (8 of 8 PASSED)
- Facts I can use:
  - Main score: Sharpe ratio = return compared with risk (how bumpy the ride was). Decides who wins.
  - Also: total return, max drawdown (biggest drop from a high point), turnover (how often it switches; each switch costs a 0.1% fee).
  - Two human-like mistakes: recency bias (copying the last few days) and herding (the team copying each other). My formulas for these are still to come.
  - The formulas were written down before any results.

A fair test (35s):
- How I stop myself (and the AI) from cheating.
- On screen:
  1. GitHub commit history: PROTOCOL.md committed 16 Nov (de30a98), before any AI ran.
  2. Terminal: `python Src/backtest_engine.py` (replays 2008 day by day with $10,000).
  3. Terminal: the look-ahead alarm catching my cheating decider. (Only if test_cheating.py is done. If not, skip and say "next".)
- Facts I can use:
  - Rules written first, so I can't change them to suit the results.
  - The decider only sees prices up to today, and earns tomorrow's change.
  - The 2024 windows are kept back until the very end.
  - Control groups: always buy, always cash, and (soon) a random coin-flip decider.

First AI test (35s):
- The AI's first real decisions.
- On screen: `python Src/effort_test.py` (shows the table, makes no new calls), then 1 or 2 of its reasons from the run.
- Facts I can use:
  - It only sees 120 days of prices scaled to 100: no dates, no fund name, no news. So it can't remember what really happened.
  - It must reply with a vote (1 = own, 0 = cash) and a one-sentence reason.
  - 45 calls on 2005 (not a test year), all valid, cost €0.17.
  - Low, medium and high effort all came out the same. 2005 was a calm, rising year, so it voted 1 every time.
  - Every call is recorded: message, reply, tokens, cost.

Next steps and AI use (20s):
- What's left, and how I use AI honestly.
- On screen: TODO.md (Sections 6 to 9), then AI_USE_LOG.md
- Facts I can use:
  - Next: the team of 4 AIs (analyst, risk manager, contrarian, portfolio manager), then the full run on all 108 windows, then the statistics (Wilcoxon test and bootstrap ranges).
  - If the AI doesn't beat the simple rule, that's still a real result.
  - Claude helps write code. Every piece is logged, along with what I checked.

Total: 30 + 40 + 35 + 35 + 20 = 2:40

Before recording:
- [ ] Test the headphone mic vs the laptop mic
- [ ] Close email, chats and other tabs
- [ ] VS Code font bigger (Cmd and + a few times)
- [ ] Terminal open, `source .venv/bin/activate` done
- [ ] GitHub commit history open in the browser
- [ ] One clip per section, 2 takes each
- [ ] Export as MP4, submit through the link in the email, by 5 Dec
