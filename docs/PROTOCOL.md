# Protocol: the rules of my experiment

I wrote these rules **before running any AI**. The date this file was first saved on GitHub proves it.

After that date, I don't change them. If I really have to change something, I write it in "Changes after the first commit" at the bottom, with the date and the reason.

## What I'm testing

Five deciders. Each one decides, again and again, whether to own a fund or hold cash.

1. **Buy and hold:** buys on the first day and never sells.
2. **Baseline rule:** owns the fund when the 50-day average price is above the 200-day average, otherwise holds cash.
3. **Random decider:** a coin flip with a fixed seed. It switches about as often as the baseline rule.
4. **Single AI agent:** one AI.
5. **Team of 4 AI agents:** analyst, risk manager, contrarian and portfolio manager.

---

## My decisions

### 1. Which funds

**Choice:** SPY (the 500 biggest US companies), QQQ (the 100 biggest tech-heavy US companies) and EFA (big companies in Europe, Japan and other countries). 

**My reason:** I chose funds, not single companies, so I'm not picking one outstaning performer and getting a better market overall average. Individual reasons: SPY: 500 biggest and it is a staple. QQQ: Because they are focused on tech and that is relevant today. EFA: To lookn outside of the States.

### 2. Time windows

**Choice:** 6 months each: 1 January to 30 June, and 1 July to 31 December, from 2006 to 2024. That makes 38 windows for each fund. 2005 is not a window, so every decider has enough past prices from the first day.

**My reason:** Half-year windows give 38 tests instead of 19, so no single period, such as 2008, can decide the result. Six months is still long enough for prices to move, and calendar half-years are fixed and easy to reproduce. The windows are not fully independent, but more of them still lowers the risk that one period drives the outcome.

### 3. The windows kept back until the end

**Choice:** both 2024 windows, for all 3 funds. They are only run once, at the very end, after everything else is finished. That leaves 36 test windows for each fund (108 in total).

**My reason:** I kept both windows to have enough test windows, making sure the moel isnt overfit to the training data and only one window as a test could lead to things randomly working out.

### 4. How often each decider decides

**Choice:** once a week. Every decider uses the same schedule, so it's fair. Between decisions, the position stays the same.

**My reason:** It would coost a significant amount more and I currently cannot afford that.

### 5. The trading fee

**Choice:** 0.1% of the money, every time a decider switches between the fund and cash.

**My reason:** Very realistic to the real life, though not too harsh on switching. Definitely not 0%.

### 6. The baseline rule's averages

**Choice:** 50 days and 200 days (the "golden cross"), instead of 20 and 50.

**My reason:** 50/200 is the most studied rule, so it's a fair test.

### 7. My main score

**Choice:** the Sharpe ratio. The formula is in docs/METRICS.md. I also report total return, max drawdown, turnover, recency bias and herding bias, but the Sharpe ratio decides who did best.

**My reason:** It shows the return for the risk taken. The usual(best) way to compare trading strategies.

### 8. My main test

**Choice:** the Wilcoxon signed-rank test. It compares two deciders window by window.

**My reason:** Chose it because it compares two deciders window by window. Doesn't assume the results follow a bell curve. 

### 9. The AI model

**Choice:** `claude-sonnet-5-5`, the same model for every AI run. No back-up model is ever swapped in.

**My reason:** Stays within budget while still being a powerful model.

### 10. The "identical voting" test

**Choice:** not included. I test buy and hold, the baseline rule, the random decider, the single agent and the team of 4.

**My reason:** I already have included the baseline arm the single agent and the four agent team this would only add extra cost with little benefit.

### 11. Real dates and fund names

**Choice:** hidden. The AI sees "Day 1, Day 2, ..." instead of dates, and "a fund" instead of SPY, QQQ or EFA.

**My reason:** just in case the AI remembers things such as the 2008 crash or anything else on different days with companies.

### 12. How many past days the AI sees

**Choice:** the last 120 trading days (about 6 months).

**My reason:** so it sees far back enough into the past to make reasonable decision.

### 13. Does the AI know what it holds?

**Choice:** yes. Every message says "You currently own the fund" or "You currently hold cash". The single agent and the team are told in exactly the same way.

**My reason:** real traders can see it so its more realistic.

### 14. The team's order and what each AI sees

**Choice:** analyst, then risk manager, then contrarian, then portfolio manager. Each one sees the same price summary as the single agent, plus the answers of the AIs before it. The portfolio manager's vote is the team's decision.

**My reason:** To simulate real scenarios, maybe a further development of the project might look at different configurations.

### 15. How many times each AI run is repeated

**Choice:** 2 times.

**My reason:** Looks at it over a two tests to ensure it wasn't a fluke.

### 16. Budget

**Choice:** at most €400 on the AI, in total.

**Estimate:** about €280 for the full run, plus about €25 for testing. This is a rough guess and could be half or double. Before the full run, I measure the real cost with a small test and write it here.

**My reason:** Cannot afford to put too much money into something that I am not sure how well it will turn out.

### 17. AI settings

**Model:** `claude-sonnet-5-5` only (see #9). If the AI refuses a request, no back-up model is used.

**If a call fails or the AI refuses:** the run stops and the error is reported. No vote is made up, and the position is not filled in.

**Longest answer allowed:** 4,000 tokens.

**Effort level:** chosen from a small test before any real window is run.
- Test days: 5 decision days in July to December 2005. 2005 is not a test window, so this test never touches a reported result.
- Each effort level (low, medium, high) is run 3 times on the same 5 days.
- I choose using only: cost per call, whether every reply is valid, and how often the 3 repeats agree. Never on which level makes the most money, because that would be tuning.
- Chosen level: Medium (filled in after the test, before any real window is run)

**My reason:** 
I chose claude-sonnet-5-5 Effort level: Medium (see #9).  If the call fails or the AI refuses, the runs stops because I would need to fix any issues and a blank line is bad for the data. I chose medium as the cost per call call(€0.0037) was identical. I Still bellieve choosing low would really hinder the AIs ability to make a good decision, especially when it comes to a key moment. All of the effort levels gave the exact same answers so I dont think it would fully be worth spending extra on the High effort. The test was very easy though, 2005 was calm and rising.

---

## Smaller rules Claude suggested (read these and change any you disagree with before you commit)

- **Decision days:** a decider decides on the first trading day of each window, and then every 5 trading days after that.
- **Start of each window:** every decider starts in cash with $10,000. Buying on the first day counts as a switch and pays the fee.
- **Past prices:** the program gives every decider all prices from 3 January 2005 up to the decision day. The AI is then shown only the last 120 days of those.
- **Prices shown to the AI:** scaled so that the first day it sees is 100. Real price levels could give away which fund or year it is.
- **The 3 repeats:** for the main test, each window's AI score is the average of its 3 repeats.
- **The main comparisons:** (1) single agent vs the baseline rule, (2) team vs the baseline rule, (3) team vs single agent. Each one uses the Sharpe ratio of all 108 test windows.
- **Luck or real:** a difference counts as real if the Wilcoxon test gives p < 0.05. I also report 95% bootstrap confidence ranges.
- **AI settings:** the effort level and the longest answer allowed are chosen during the small test run, and written here before the full run.
- **Data:** QQQ and EFA prices are downloaded the same way as SPY (adjusted close, 2005 to 2024), checked against Yahoo Finance, and locked.

---

## Changes after the first commit

| Date | What changed | Why |
|------|--------------|-----|
| 16/11/2026 | Fixed spelling errors & made #6 more clear and concise | To look more polished and precise when presented. |
| 21/11/2026 | Added #17 AI settings: no back-up model, stop on errors, 4,000 tokens, effort chosen from a 2005 test | Needed before any AI is run. Fixed now, before seeing any AI results. |
| 02/12/2026 | I filled in the effort level decision in #17 and the reason why I picked that. | It neede to be filled in after the test but before the real run. |
| 20/12/2026 | I changed the test repeats to 1 | I dont have the budget to run evrything right now. I migth change it back on wednesday as thats when i get paid but i want to finish the project now. |
| 1/1/2027 |Confirmed that the tests had been ran and that the final cost was €60.47 |Good for recording what happened.|