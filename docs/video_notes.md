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

Hello, my name is Roan Hutchinson, and this is a brief explanation of my project, Agents vs Analysts, for the Stripe Young Scientist & Technology Exhibition 2027.
My research question for this project was: Do Multi-Agent AI Systems Reduce Behavioural Bias in Automated Investment Decisions?
To simplify that language down, I am asking if a team of AI agents working together can reduce bias seen in humans, such as herding and recency bias, when making decisions on investment and funds.
I chose this project because I have an interest in AI in the field of trading and investment.
With a rise in the use of AI, I believe it to be essential how different factors affect the performance of AI is known.
My main score for how well the AI agents do will be the Sharpe Ratio. [SLIDE 1]
That might sound complicated, but it's really not.
The Sharpe Ratio equals excess return, which is your portfolio's return minus the risk-free rate, all over volatility, the standard deviation of those returns.
Standard deviation is just how much your results swing up and down on average.
I will also show the total return [SLIDE 2], max drawdown [SLIDE 3], turnover rate [SLIDE 4], the fee cost [SLIDE 5], herding [SLIDE 6], and recency bias [SLIDE 7].
All of these formulae were written down before any test windows were run.
I chose these so I can see any flaws clearly without my own bias getting in the way.
Now I'm going to explain how I make sure my test is fair.
Before I ran any of the AI, I had written down every bit of rules of my experiment in a file called PROTOCOL.md. [show GitHub commit history]
You can see here on github that I saved it on the 16th of November before any of the results existed.
This means I can’t change the rules later to make my results look better.
My backtest engine replays the past day by day, and every test starts with 10,000 dollars. [run backtest_engine.py]
On each day, a decider can only see prices up to that day, never the future.
To prove that, I wrote a decider that cheats on purpose by peeking at tomorrow's price. [run test_cheating.py]
My look-ahead alarm caught it and stopped the program.
I also keep the 2024 data hidden until the very end, so I can't tune anything to fit it.
Next is my first real AI test.
The AI is shown 120 days of prices, scaled so that the first day is 100.
It sees no dates, no fund name and no news, so it can't just remember what happened in history.
It has to reply with a vote, 1 to own the fund or 0 to hold cash, and a one-sentence reason.
I ran 45 test calls on 2005, which is not one of my test years, to choose how hard the AI should think. [run effort_test.py]
Every reply was valid, and the whole test cost 17 cent.
All three effort levels cost the same and gave the same answers, so I chose medium, to avoid limiting the AI's thinking.
2005 was a calm, rising year, so the AI voted to own the fund every time.
Here is one of the reasons it gave. [show one reason and read it out]
Finally, what comes next.
I will build a team of four AI agents: an analyst, a risk manager, a contrarian and a portfolio manager.
Then I will run every decider on all 108 test windows, and use statistics to check if any difference is real or just luck.
If the AI doesn't beat the simple rule, that is still a real result, and I will report it honestly.
I use Claude to help write code, and every piece is recorded in my AI use log, along with what I checked. [show AI_USE_LOG.md]
Thanks for watching.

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