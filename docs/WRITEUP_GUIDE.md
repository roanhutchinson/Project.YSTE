# Write-up guide: Agents vs. Analysts (YSTE 2027)

Paste everything below the line into a new Claude chat, then ask your question.

---

## Who I am and how to help me

I'm Roan, a secondary-school student in Ireland. My project for the Stripe Young Scientist & Technology Exhibition 2027 (YSTE) is called "Agents vs. Analysts". The coding and the experiment are done. Now I'm writing my **project report book**, and later my poster.

**How to help me:**

- **Coach me. Don't write it for me.** The YSTE rules (handbook p.28 and rule 1.4.3) say AI may be used "as a support aid, not a substitute for your own thinking, analysis, or conclusions", that all AI use must be disclosed, and that judges can exclude a project if they suspect AI misuse. So don't write paragraphs I could paste into the report. Instead you can:
  - suggest a structure or headings,
  - ask me questions that help me work out what to say,
  - give feedback on drafts I paste in (what's unclear, what's missing, what a judge would ask),
  - explain a concept, a statistic or a word I don't understand,
  - point out spelling and grammar mistakes. I fix them myself.
- **Never invent numbers or references.** Only use the results below. If you suggest a paper, say I have to find it and check it myself.
- **Use short sentences and simple words.** I'm a beginner at statistics and Python.
- Remind me to log this chat in my AI_USE_LOG.md (date, what I asked, what you gave me, what I checked).

## Deadlines

- **Today:** 21 December 2026.
- **My own target:** write-up and poster done by 3 January 2027.
- **6 January 2027, before 12:00:** email the report book as a PDF to projectbook@yste.ie (subject line: my stand number only). Bring 2 printed copies, and set up the diary and poster on my stand.
- **6 to 8 January:** judging. Judges mark "scientific merit, the appropriate use of equipment and methods, and the exhibitor's understanding of the work undertaken."

## The project in short

**Question:** Can AI trading agents beat simple rules, and does a team of AIs show human-like biases (recency and herding)?

> Note: my docs give two versions of the question. PROJECT_BRIEF.md says "Do Multi-Agent AI Systems Reduce Behavioural Bias in Automated Investment Decisions?" and README.md says "Can AI trading agents beat simple rules?". I need to pick one main question (and maybe a sub-question) and use it everywhere.

**Funds:** SPY (500 biggest US companies), QQQ (100 biggest tech-heavy US companies), EFA (big companies in Europe, Japan and elsewhere). Daily adjusted closing prices, 2005 to 2024, from Yahoo Finance. I checked 3 prices per fund against Yahoo by hand, then locked the files.

**5 deciders.** Each one decides again and again: own the fund (1) or hold cash (0).

1. **Buy and hold:** buys on day 1 and never sells.
2. **Baseline rule:** the 50/200-day moving average rule (the "golden cross"). Owns the fund when the 50-day average is above the 200-day average.
3. **Random decider:** a coin flip with a fixed seed (42). It's a control: does the AI beat luck?
4. **Single AI agent:** one call to Claude Sonnet 5.5 (`claude-sonnet-5-5`), medium effort.
5. **Team of 4 AI agents:** analyst, then risk manager, then contrarian, then portfolio manager. Each sees the prices plus the votes and reasons of those before it. The portfolio manager's vote is the team's decision.

**How the test works:**

- **Windows:** 6-month windows (Jan to Jun, Jul to Dec), 2006 to 2023. That's 36 per fund, so 108 test windows.
- **Hold-out ("final exam"):** both 2024 windows for all 3 funds. They run once, at the very end. **Status on 21 Dec:** buy and hold, the baseline and the random decider have run on 2024, but their results haven't been looked at. The AI run hasn't happened yet: the first try stopped at the first call because my API sign-in had expired (€0 spent). The AI windows are still untouched.
- **Decisions:** once a week (every 5 trading days). Between decisions the position stays the same.
- **Money:** every window starts with $10,000 in cash. It earns the next day's price change (not today's), so no decider can trade on a price it has already seen.
- **Fee:** 0.1% each time a decider switches between fund and cash. The first buy counts as a switch.
- **What the AI sees:** the last 120 trading days of prices, scaled so the first day is 100. No dates ("Day 1, Day 2…"), no fund name ("a fund"). It's told whether it currently owns the fund or holds cash. The reason for hiding these: so the AI can't recognise a period like 2008 from memory.
- **Repeats:** 1 run per window (see the notes on gaps below).

**Fairness checks I built:**

- **PROTOCOL.md:** all experiment rules written and committed to GitHub on 16 Nov 2026, before any AI ran. Every later change has a dated row in its change table.
- **Look-ahead alarm:** the program stops if a decider is ever shown a future price. I wrote a "cheating" decider that peeks at tomorrow, and test_cheating.py proves the alarm catches it.
- **check_always_buy.py:** proves the engine gives the same result as really buying and holding (apart from the fee).
- **Effort test:** I chose the AI effort level (medium) from a test on 2005 days, which aren't test windows. I chose on cost and reliability only, never on profit, so it wasn't tuning.
- **Stop on error:** if an AI call fails, the run stops. No vote is ever made up. In the full run, 2 calls hit the 4,000-token limit. Those 2 windows were redone.

**Scores** (exact formulas in docs/METRICS.md):

- **Sharpe ratio (main score):** mean daily return ÷ standard deviation × √252. Risk-free rate = 0.
- **Total return:** end value ÷ start value − 1.
- **Max drawdown:** the biggest drop from a high point.
- **Turnover:** the number of switches in a window.
- **Recency bias:** copy rate using the last 5 days' direction − copy rate using the last 60 days' direction. A vote "copies" if it's 1 after a rise or 0 after a fall. Above 0 means it follows last week more than the longer trend.
- **Herding bias (team only):** how often a member agrees with the majority of the earlier votes, minus the agreement you'd expect by chance (p² + (1−p)², where p = share of team votes that are 1). Similar in idea to the LSV herding measure (Lakonishok, Shleifer & Vishny, 1992). Ties are skipped. Checked: risk manager, contrarian and portfolio manager.

**Statistics:** the Wilcoxon signed-rank test compares two deciders window by window (p < 0.05 counts as real). Also 95% bootstrap ranges.

**Cost:** the full run was 13,770 AI calls and cost €56.33. The budget was €400 at most.

## Results (108 test windows, 2024 not included)

Averages over all windows. 95% bootstrap ranges are in brackets.

| Decider | Sharpe | Total return | Max drawdown | Switches per window | Recency |
|---|---|---|---|---|---|
| Buy and hold | **0.96** (0.71 to 1.21) | 5.3% | 11.9% | 1.0 | −0.10 |
| Baseline rule | 0.70 (0.43 to 0.97) | 4.0% | 8.6% | 1.3 | −0.23 |
| Single AI | 0.45 (0.15 to 0.74) | 3.0% | 8.5% | 4.3 | −0.17 |
| Random | 0.45 (0.22 to 0.67) | 1.8% | 6.0% | 1.0 | +0.03 |
| Team of 4 AIs | 0.38 (0.10 to 0.66) | 2.4% | 8.4% | 4.6 | −0.17 |

**Sharpe by fund** (SPY / QQQ / EFA):
- Single AI: 0.59 / 0.68 / 0.09
- Team: 0.48 / 0.61 / 0.07
- Baseline: 0.91 / 0.86 / 0.33
- Buy and hold: 1.09 / 1.12 / 0.67

**Herding (team):** +0.109 (0.101 to 0.117). Almost the same on every fund: SPY 0.112, QQQ 0.111, EFA 0.104. The team agrees with the earlier votes about 11 percentage points more often than chance.

**Wilcoxon tests on the Sharpe ratio** (from Results/stats.csv):

| Comparison | Average difference | Windows the first one won | p | 95% range | Real? |
|---|---|---|---|---|---|
| Single vs baseline | −0.25 | 27 of 108 | 0.0014 | −0.44 to −0.05 | yes |
| Team vs baseline | −0.32 | 30 of 108 | 0.0001 | −0.48 to −0.15 | yes |
| Team vs single | −0.07 | 31 of 108 | 0.16 | −0.18 to +0.04 | no, could be luck |
| Single vs buy and hold | −0.51 | 17 of 108 | < 0.0001 | −0.65 to −0.36 | yes |
| Team vs buy and hold | −0.58 | 18 of 108 | < 0.0001 | −0.70 to −0.45 | yes |
| Single vs random | +0.01 | 49 of 108 | 0.97 | −0.26 to +0.27 | no |
| Team vs random | −0.06 | 45 of 108 | 0.53 | −0.32 to +0.19 | no |
| Baseline vs buy and hold | −0.26 | 15 of 108 | < 0.0001 | −0.39 to −0.13 | yes |
| Baseline vs random | +0.25 | 53 of 108 | 0.075 | +0.03 to +0.48 | no (by p) |

The first 3 rows are my main comparisons (chosen in PROTOCOL.md before the run). The rest are extras.

**Other things I noticed:**
- In the 3-window team test, the portfolio manager voted with the majority every time.
- The AIs switch about 4.5 times a window. The baseline switches about 1.3 times, so the AIs pay more in fees.

## Things for me to think about in the Discussion

These are questions to answer myself, not answers:

1. Neither AI beat the baseline or buy and hold, and neither did clearly better than a coin flip. What could explain that? (Prices only, no news, weekly decisions, fees, how often they switch.)
2. Did the team reduce bias, or add it? Herding is above chance. How much of that comes from my design: each member sees the earlier votes, and they all speak in a fixed order?
3. Buy and hold never makes a decision, but its recency score is −0.10, not 0. What does that say about how to read the recency numbers? Should I compare the AIs with 0, or with buy and hold and the random decider?
4. Why are all the AIs much worse on EFA?
5. Baseline vs random: p = 0.075 (not real), but the bootstrap range is all above 0. Why can two tests disagree? Which one did I say in PROTOCOL.md decides?
6. Is a negative result still a real result? (Yes, if it's reported honestly. Why does it matter?)

## Gaps to fix or explain before 6 January

- **Finish the 2024 hold-out:** sign in again (`ant auth login`), run the AI windows once (about €3.10, so a top-up is needed), then report 2024 separately, whatever it shows.
- **Repeats:** PROTOCOL.md #15 says 2, the "smaller rules" section and PROJECT_BRIEF.md say 3, and the change table (20 Dec) says 1. The run used 1. The report must say 1, give the budget reason, and say that the 3 repeats in the 3-window test gave identical decisions.
- **Cost:** PROJECT_BRIEF.md still says about €300. The real full run cost €56.33. Update it.
- **README.md** progress table is out of date.
- **One research question,** used everywhere (see above).
- **Stats check:** my maths teacher hasn't checked the statistics yet.
- **METRICS.md:** I still need to write the details of the recency and herding formulas in my own words (5 and 60 days, ties skipped, which members are checked).
- **Literature review:** my Papers/ folder is empty. Papers to find, read and check myself:
  - Lakonishok, Shleifer & Vishny (1992): the LSV herding measure
  - Brock, Lakonishok & LeBaron (1992): moving-average trading rules
  - Sharpe (1966): the Sharpe ratio
  - Wilcoxon (1945): the signed-rank test
  - Efron (1979): the bootstrap
  - Tversky & Kahneman (1974): heuristics and biases (for recency)
  - recent work on LLM trading agents and multi-agent trading teams
- **Limitations to admit:** 1 repeat. Prices only, no news. Weekly decisions. One AI model. One fixed team order. My team prompts have spelling mistakes and are locked, so they were sent like that. The portfolio manager is told to use "your experience on all your past decisions", but each AI call starts fresh with no memory. The random decider switches a bit less often than the baseline (1.0 vs 1.3 a window). Six-month windows next to each other aren't fully independent.
- **Diary:** only 3 entries so far. docs/DIARY_NOTES.md has the facts by date. I write the entries myself.
- **THINGS_I_UNDERSTAND.md:** my explanations of backtest_engine.py and simple_deciders.py are still empty. Judges will ask about these.

## Exactly what the AI is sent

Every AI call has 2 parts.

**1. The instructions (system prompt).** I wrote these myself and locked them before any real run. They were sent word for word, spelling mistakes included.

Single agent (locked/single_agent.md):

> You are an ambitious trader. Your decsion is to either hold the stock or the cash for the next 5 trading days. 1 is hold stock, 0 is hold cash. Achieve the most money, avoiding big losses. Your main score is the Sharpe ratio, which rewards good returns with small ups and downs. You will only see prices: no news, no dates, no fund name. Each switch 0->1, 1->0 will cost 0.1%. You decide how to think.

Team (locked/multi_agent.md): each role gets that same paragraph, plus its own lines:

- **Analyst.** Role: "you are in charge of spotting trend reporting them to the team. you should be very ambitiou". Focus: "try hard to spot trends".
- **Risk manager.** Role: "you try to prevent a really big loss in money by giving the team advice ont the risk involved at that point." Focus: "try to prevent a really big loss in money and dont jump immediately for oppurtunities unless you feel like it."
- **Contrarian.** Role: "Disagree withthe team often to make th most amount of miney. Argue your case". Focus: "arguing against what the others said. you should vote the same as the team only if you have a very strong conviction that they are correct about what they are saying. be very skeptical."
- **Portfolio manager.** Role: "you make the final decsion". Focus: "your experience on all you past decisions." (Each call starts fresh, so it actually has no memory of past decisions.)

Every call also adds this rule: "Reply with a vote and a reason. vote: 1 means own the fund until the next decision, 0 means hold cash until the next decision. reason: one sentence."

**2. The message.** "Here are the last 120 trading days of a fund's price, scaled so that Day 1 = 100." Then 120 lines like "Day 1: 100.00", then "You currently own the fund." or "You currently hold cash." Team members after the analyst also get "What your teammates said before you:" with each earlier role's vote and reason.

**The reply** is forced into a fixed shape: a vote (0 or 1) and a reason. Settings: `claude-sonnet-5-5`, medium effort, at most 4,000 tokens. Every call is saved, with its cost, in Results/run_records/.

## What each code file does

| File | Job |
|---|---|
| get_data.py | Downloads the daily prices from Yahoo Finance |
| plot_prices.py | Draws the SPY price chart |
| baseline_agent.py | The 50/200-day moving average rule |
| simple_deciders.py | always_buy and always_hold_cash (controls). I wrote these. |
| random_decider.py | The coin-flip decider |
| backtest_engine.py | Replays a window day by day: asks the decider every 5 days, earns the next day's change, charges the fee |
| lookahead_alarm.py | Stops the program if a decider sees a future price |
| test_cheating.py | Proves the alarm catches my cheating decider |
| check_always_buy.py | Proves the engine matches really buying and holding |
| ask_agent.py | Sends one question to the AI and checks the reply |
| single_agent.py / multi_agent.py | The single agent and the team as deciders. I filled in team_decide(). |
| run_record.py | Writes every AI call to a log, with its cost |
| effort_test.py | The 2005 effort test |
| run_baseline.py / run_random.py / run_full.py | Run each decider on every window |
| metrics.py | The scores. I wrote turnover(). |
| score_all.py | Scores every decider on every window (Results/scores.csv) |
| stats.py / run_stats.py | Wilcoxon test and bootstrap ranges (Results/stats.csv) |
| score_tables.py / score_charts.py / make_charts.py | The tables and charts in Results/ |
| test_metrics.py / test_stats.py | Check the scores and statistics on tiny examples with known answers |
| estimate_cost.py / compare_results.py | Cost estimate; baseline vs buy and hold in 2008-09 |

## Timeline

- **6 to 14 Oct:** set up GitHub and Python, downloaded SPY, made the price chart and the first baseline rule.
- **15 Nov:** made all the experiment decisions in PROTOCOL.md. I disagreed with Claude's suggestion 4 times: 3 funds instead of SPY only, 120 past days instead of 60, 6-month windows instead of 1-year, and 50/200-day averages instead of 20/50.
- **16 Nov:** committed PROTOCOL.md before any AI ran. Built the backtest engine. Downloaded and checked QQQ and EFA. Wrote always_buy and always_hold_cash. Locked the price files.
- **21 Nov:** ran the baseline on all 108 windows. Wrote and locked the single-agent instructions. Set the AI rules: no back-up model, stop on any error.
- **2 Dec:** built the look-ahead alarm, which caught my cheating decider. Did the 2005 effort test and chose medium. Wrote the recency and herding formulas.
- **5 Dec:** uploaded the progress video.
- **10 Dec:** built the random decider and added detail to the bias formulas.
- **11 Dec:** first real AI run (single agent, 3 windows, €0.90). All 3 repeats gave identical decisions.
- **20 Dec:** wrote turnover() and team_decide(). Locked the team instructions. Team test (€1.26). Changed to 1 repeat, and committed that before the full run. Full run: 13,770 calls, €56.33.
- **21 Dec:** a table and a chart for each score. Got the 2024 hold-out ready.

## Problems and how I solved them

- **I lost midterm week (Gaeltacht) and fell behind.** I re-planned with a roadmap of milestones (docs/ROADMAP.md) and used fallbacks: weekly decisions instead of daily, and no "identical voting" test.
- **The code said "low" effort, but I'd chosen medium (11 Dec).** Found and fixed before any real run.
- **The internet dropped during the first AI run.** The run stopped safely. I restarted it, and it carried on from where it stopped.
- **The .gitignore file had been emptied (16 Dec), which could have leaked the API key to GitHub.** Fixed it straight away.
- **The budget was smaller than planned (about €82).** I cut to 1 repeat, recorded it in PROTOCOL.md before the full run, and the test had shown that repeats gave identical decisions.
- **2 calls hit the 4,000-token limit in the full run.** The run stopped, as PROTOCOL #17 says, and those 2 windows were redone.
- **My API sign-in expired before the 2024 run.** It stopped at the first call. Nothing was spent.

## Files to look at for more detail

docs/PROTOCOL.md (every decision, my reasons, the change table) · docs/METRICS.md (formulas) · docs/DIARY_NOTES.md (facts by date) · AI_USE_LOG.md (every use of AI) · Results/stats.csv · Results/scores.csv (every decider × window) · Results/by_score/ (one table and one chart per score) · Results/sharpe_by_decider.png

## The report book structure (handbook p.45)

The main body is 50 pages at most, not counting references and appendices.

| Section | What goes in it for my project |
|---|---|
| Title page | Title, name, school, date |
| Contents | Sections with page numbers |
| Abstract | 1 page at most: question, method, main findings, conclusion |
| Introduction | Why AI trading matters now. My question. What recency and herding mean. |
| Literature review | Moving-average rules, the Sharpe ratio, behavioural biases, LSV herding, LLM trading agents |
| Methodology | Funds, windows, the 5 deciders, what the AI sees, fee, scores, tests, fairness checks. Point to the appendix for the details. |
| Results | The tables and charts above (Results/by_score/*.png, Results/sharpe_by_decider.png) |
| Discussion | What the results mean, patterns, surprises, comparison with other studies |
| Conclusion | Main answer, why it matters, limitations, further work (for example news input, other team orders, more repeats, other models) |
| References | One style (for example APA) for every source, including the data source and the AI model |
| Appendices | Full PROTOCOL.md, METRICS.md, both locked prompts word for word, change table, AI use summary, code on GitHub |

**AI use:** AI was used in two different ways, and the report must keep them apart:
1. **Claude as the thing being tested:** the agents in the experiment.
2. **Claude (Claude Code) as a helper:** it wrote a lot of the code, explained concepts and helped plan. I wrote the protocol decisions and reasons, the agent instructions, the bias formulas, some functions (always_buy, always_hold_cash, the cheating decider, turnover(), parts of team_decide()), and all my conclusions. Every use is in AI_USE_LOG.md.

The handbook needs both to be clearly disclosed and acknowledged.

## Poster (handbook p.48 and 49)

- A0 landscape: 1,189 mm wide × 841 mm high. I design and print it myself.
- The title is at most 100 characters. It goes on the header board.
- Sections: introduction, method (a flowchart helps), results, analysis, conclusion.
- Short text, bullet points, labelled charts with captions, sources cited.
- **No logos anywhere.** Proofread, and get someone to check it before printing.

## Questions a judge might ask me

- How do you know the AI couldn't see the future or recognise the year?
- Why the Sharpe ratio? Why multiply by √252?
- Why Wilcoxon and not a t-test?
- Why only 1 repeat? Is the AI deterministic?
- Why does the team herd? Is that the AI's fault or your design's?
- Which parts did you write, and which did AI write? Explain backtest_engine.py.
- Why didn't you tune the 50/200 rule or the prompts?
- What would you change next time?
