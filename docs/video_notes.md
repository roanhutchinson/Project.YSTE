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

---

## Basic Visual Guide

- Me on the left. Screen and slides on the right.
- Whenever I mention a score, show its formula on the right (see "On-screen formulas" below).
- **[SLIDE n]** in the script = put that formula up as I say it.

---

## Script

Hello, my name is Roan Hutchinson, and this is a brief explanation of my project, Agents vs Analysis, for the Stripe Young Scientist & Technology Exhibition 2027.
My research question for this project was: Do Multi-Agent AI Systems Reduce Behavioural Bias in Automated Investment Decisions?
To simplify that language down, I am asking if a team of AI agents working together can reduce bias seen in humans, such as herding and recency bias, when making decisions on investment and funds.
I chose this project because I have an interest in AI in the field of trading and investment.
With a rise in the use of AI, I believe it to be essential how different factors affect the performance of AI is known.
My main score for how well the AI agents do will be the Sharpe Ratio. [SLIDE 1]
That might sound complicated, but it's really not.
The Sharpe Ratio equals excess return, which is your portfolio's return minus the risk-free rate, all over volatility, the standard deviation of those returns.
Standard deviation is just how much your results swing up and down on average.
I will also show the total return [SLIDE 2], max drawdown [SLIDE 3], turnover rate [SLIDE 4], the fee cost [SLIDE 5], herding [SLIDE 6], and recency bias [SLIDE 7].
All of these formulae were written down before any actual money was spent on runs.
I chose these so I can see any flaws clearly with my own bias getting in the way.
NOW I WILL EXPLAIN HOW I MAKE SURE MY TEST IS FAIR.
BEFORE I RAN ANY AI, I WROTE DOWN ALL THE RULES OF MY EXPERIMENT IN A FILE CALLED PROTOCOL. [show GitHub commit history]
YOU CAN SEE ON GITHUB THAT I SAVED IT ON THE 16TH OF NOVEMBER, BEFORE ANY RESULTS EXISTED.
THIS MEANS I CAN'T CHANGE THE RULES LATER TO MAKE MY RESULTS LOOK BETTER.
MY BACKTEST ENGINE REPLAYS THE PAST DAY BY DAY, AND EVERY TEST STARTS WITH 10,000 DOLLARS. [run backtest_engine.py]
ON EACH DAY, A DECIDER CAN ONLY SEE PRICES UP TO THAT DAY, NEVER THE FUTURE.
TO PROVE THAT, I WROTE A DECIDER THAT CHEATS ON PURPOSE BY PEEKING AT TOMORROW'S PRICE. [run test_cheating.py]
MY LOOK-AHEAD ALARM CAUGHT IT AND STOPPED THE PROGRAM.
I ALSO KEEP THE 2024 DATA HIDDEN UNTIL THE VERY END, SO I CAN'T TUNE ANYTHING TO FIT IT.
NEXT IS MY FIRST REAL AI TEST.
THE AI IS SHOWN 120 DAYS OF PRICES, SCALED SO THAT THE FIRST DAY IS 100.
IT SEES NO DATES, NO FUND NAME AND NO NEWS, SO IT CAN'T JUST REMEMBER WHAT HAPPENED IN HISTORY.
IT HAS TO REPLY WITH A VOTE, 1 TO OWN THE FUND OR 0 TO HOLD CASH, AND A ONE-SENTENCE REASON.
I RAN 45 TEST CALLS ON 2005, WHICH IS NOT ONE OF MY TEST YEARS, TO CHOOSE HOW HARD THE AI SHOULD THINK. [run effort_test.py]
EVERY REPLY WAS VALID, AND THE WHOLE TEST COST 17 CENT.
ALL THREE EFFORT LEVELS COST THE SAME AND GAVE THE SAME ANSWERS, SO I CHOSE MEDIUM, TO AVOID LIMITING THE AI'S THINKING.
2005 WAS A CALM, RISING YEAR, SO THE AI VOTED TO OWN THE FUND EVERY TIME.
HERE IS ONE OF THE REASONS IT GAVE. [show one reason and read it out]
FINALLY, WHAT COMES NEXT.
I WILL BUILD A TEAM OF FOUR AI AGENTS: AN ANALYST, A RISK MANAGER, A CONTRARIAN AND A PORTFOLIO MANAGER.
THEN I WILL RUN EVERY DECIDER ON ALL 108 TEST WINDOWS, AND USE STATISTICS TO CHECK IF ANY DIFFERENCE IS REAL OR JUST LUCK.
IF THE AI DOESN'T BEAT THE SIMPLE RULE, THAT IS STILL A REAL RESULT, AND I WILL REPORT IT HONESTLY.
I USE CLAUDE TO HELP WRITE CODE, AND EVERY PIECE IS RECORDED IN MY AI USE LOG, ALONG WITH WHAT I CHECKED. [show AI_USE_LOG.md]
THANKS FOR WATCHING.

---

## On-screen formulas

**SLIDE 1: Sharpe Ratio**

    Sharpe Ratio = (portfolio return − risk-free rate) / standard deviation of returns

**SLIDE 2: Total Return**

    Total Return = ((Ending Value − Beginning Value + Income) / Beginning Value) × 100

**SLIDE 3: Max Drawdown**

    drawdown     = (highest value so far − value today) / highest value so far
    max drawdown = the biggest drawdown in the window

**SLIDE 4: Turnover Rate**

    Turnover Rate = Number of Switches / Total Periods

**SLIDE 5: Fee Cost**

    Total Fee Cost = Number of Switches × 0.001 × Trade Value

**SLIDE 6: Herding**

    agreement rate = (times a member agreed with the earlier votes) / (member votes checked)
    p              = share of all team votes that are 1
    chance         = p × p + (1 − p) × (1 − p)
    herding        = agreement rate − chance

**SLIDE 7: Recency Bias**

    recency = copy rate (last 5 days) − copy rate (last 60 days)