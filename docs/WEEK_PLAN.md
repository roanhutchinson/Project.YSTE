# Week plan: Wed 16 to Sun 20 December

Goal for Sunday: every decider run on every window, the statistics done, and the results explained
(ROADMAP milestone 6). Then the write-up and poster are the only things left (milestone 7, 3 Jan).

About 1 to 2 hours a day. "You" = you, "Claude" = ask Claude, "Think" = on paper.

## Wed 16 Dec: get ready for the team

- [ ] You: Commit and push NOW. Nothing has been saved to GitHub since 5 Dec.
- [ ] You: Finish locked/multi_agent.md
  - Put `## ` in front of each role name: `## Analyst`, `## Risk manager`, `## Contrarian`, `## Portfolio manager`
  - Delete the template hints in brackets, e.g. "(what is your job on the team?)". Anything left is sent to the AI.
  - Fill in the 2 blanks: the analyst's "Focus on" and the risk manager's "Your role".
  - Decide on purpose: should the portfolio manager follow the majority, or decide freely?
- [ ] You: Freeze it: add `locked/multi_agent.md` under LOCKED in CLAUDE.md, then commit.
- [ ] You: Decide 1 or 3 repeats (the 3 repeats in the test gave identical decisions). Write the decision
      and your reason in the "Changes after the first commit" table in PROTOCOL.md, BEFORE the full run.
- [ ] You (coding): Write `turnover()` in metrics.py and the inside of `team_decide()` in multi_agent.py
- [ ] Claude: Build the full-run, scoring and statistics scripts (see the plan in the chat)

## Thu 17 Dec: test the team, then start the full run

- [ ] Claude: Run the team on the same 3 test windows (about €3.60). Check the votes make sense.
- [ ] Think: Guess: does the baseline beat buy and hold in 2008-09? Then run `python Src/compare_results.py`
- [ ] You (coding): Change the random seed from 42 to 7 and run `python Src/run_random.py` again. Write down what changed.
- [ ] Claude: Start the full run (about €188 with 3 repeats, or €63 with 1; about 3 hours). It can run while you do other things.

## Fri 18 Dec: scores and statistics

- [ ] Claude: Score every decider on every window (Results/scores.csv)
- [ ] Claude: Run the Wilcoxon tests and the bootstrap ranges for the 3 main comparisons (Results/stats.csv)
- [ ] Think: Explain each test in 1 sentence in THINGS_I_UNDERSTAND.md

## Sat 19 Dec: what does it mean?

- [ ] You: Decide what the results mean. For each of the 3 comparisons: who won, was it real (p < 0.05), and why do you think so?
- [ ] You: Look at recency and herding. Did the AIs copy last week? Did the team just agree with each other?
- [ ] Think: Do the Understanding checks in TODO.md you haven't done yet (a judge could ask any of them)

## Sun 20 Dec: the final test and tidy up

- [ ] Claude: Run every decider on the 2024 windows, ONCE (PROTOCOL.md #3). No changes after this.
- [ ] You: Update docs/STATUS.md, fill in every "What I checked" line in AI_USE_LOG.md, tick off TODO.md
- [ ] You: Commit and push

## If you fall behind

- Run SPY only first (one third of the cost and time), then add QQQ and EFA.
- 1 repeat instead of 3 saves two thirds of the cost and time.
