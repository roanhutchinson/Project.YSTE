# Feedback

## Review by Claude (AI), 21 Nov 2026

**This is not feedback from Mr Davis or any other person.** Claude wrote it on 21 Nov 2026, after reading the repo, because I had no teacher feedback yet. It is logged in AI_USE_LOG.md. I decide which points to act on.

The most important points come first.

### 1. The engine milestone isn't finished, and it was due 22 Nov
- **What I found:** the look-ahead alarm, the cheating decider and test_cheating.py are not built yet.
- **Why it matters:** the alarm is your proof that no decider can see the future. It is also one of the things the 5 Dec video is meant to show.
- **Suggested fix:** do these three Section 4 tasks before any AI work. The cheating decider is yours to write.

### 2. No results are saved yet
- **What I found:** Results/ only has spy_prices.png. The engine prints numbers, but nothing is saved to a file.
- **Why it matters:** the AI's results have to be compared with the baseline's in the same format. The 29 Nov milestone (baseline vs buy and hold chart for 2008-09) needs this too.
- **Suggested fix:** save every backtest to Results/ as a CSV with the same columns, then build compare_results.py.

### 3. The "What I checked" lines are too thin
- **What I found:** many say "Read it", "nothing" or are empty, for example the 19 Nov entry.
- **Why it matters:** this log is your evidence that the project is substantially your own work. "Read it" doesn't show you checked anything.
- **Suggested fix:** write one specific check per entry, such as "Ran check_always_buy.py, all 6 said yes, gap was $8.83 to $13.07". If you didn't check something, write "Not checked". That's still honest.

### 4. The two bias metrics aren't defined yet
- **What I found:** "Recency bias" and "Herding bias" in docs/METRICS.md are still placeholders.
- **Why it matters:** they're part of your research question, and METRICS.md says the formulas are fixed before any results are seen. They must be written before the AI runs.
- **Suggested fix:** write each one in words first, then as a formula. Herding can only be measured on the team, so think about what it compares (for example, how often each role agrees with the role before it).

### 5. You're blocked on the API key, the AI package and your instructions
- **What I found:** there's no API key yet, .venv is still on Python 3.9, and the single-agent instructions aren't written or frozen.
- **Why it matters:** the 5 Dec video needs one real AI decision. An adult has to set up the account (you must be 18 or older).
- **Suggested fix:** ask an adult this week. Set a small monthly spending limit in the console before the first call.

### 6. Some protocol reasons are thin
- **What I found:** #14 (team order) and #15 (3 repeats) have one short reason each. The "Smaller rules Claude suggested" section still says "change any you disagree with before you commit", so it isn't clear whether you accepted them.
- **Why it matters:** judges often ask "why did you choose that?". "Not a fluke" for 3 repeats needs a bit more, such as cost against reliability.
- **Suggested fix:** add a line saying you accepted the smaller rules, and on what date. Add any new reasons to the change table so the history stays honest.

### 7. Your own explanations are behind
- **What I found:** THINGS_I_UNDERSTAND.md has no answers yet for backtest_engine.py or simple_deciders.py. The diary's last entry is 23 Oct.
- **Why it matters:** being able to explain every file is your answer to "did the AI do it all?".
- **Suggested fix:** answer the backtest_engine.py questions next, because that's the file you'll be asked about most. Then catch up the diary from the dates in AI_USE_LOG.md.

### 8. Loose ends in the project folder
- **What I found:** an untracked file called "useful?" with a long Claude explanation of baseline_agent.py. STATUS.md ends with "0,1 changes to you know what", which a reader won't understand.
- **Suggested fix:** move what you want from "useful?" into your own notes, then delete it. Reword the STATUS.md line, for example: "Maybe try -1/0/+1 (shorting) as further work."

### What's going well
- PROTOCOL.md was committed before any AI was run, with your own reasons. That's strong evidence for the judges.
- The price files are checked against Yahoo and locked.
- check_always_buy.py shows the engine matches buy and hold, apart from the fee.
- Every piece of AI help is logged, including the times you disagreed with Claude.

---

## Feedback from Mr Davis

(Empty until he gives feedback. Only his own words go here, with the date.)

---

## What I'm doing about it

| Point | What I'll do | Added to TODO.md? |
|---|---|---|
| | | |
