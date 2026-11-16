# YSTE To-Do List: Agents vs. Analysts

## How to use this list

- Do the tasks from top to bottom. Only do the next task that is not ticked.
- Do one task per session.
- When you finish a task, tick it off. See "Tick off a task" below.
- Only you tick tasks off. Claude never does.

## Who does each task

- **You:** you do this task yourself. Some of these tasks include a little coding.
- **Claude:** ask Claude to do it. Claude explains the plan first. You type "go" when you are happy with the plan.
- **Think:** a thinking task. You predict, explain or work something out on paper, without a computer.

## Every time you work on the project

1. Do one task.
2. Add an entry to AI_USE_LOG.md (Claude adds this for Claude tasks, and you fill in "What I checked").
3. Write one line in your `diary` file.
4. Save a snapshot and send it to GitHub. See "Commit and push" below.

---

## How to do the basic things

Come back here whenever a task uses one of these.

**Open a file**
- Click the top icon on the left side of VS Code. It looks like two sheets of paper.
- A list of your files appears. Click a file to open it.
- Or: press Cmd+P, type part of the file's name, and press Enter.

**Save a file**
- Press Cmd+S.
- If the file's tab has a white dot, the file is not saved yet.

**Open the terminal**
- The terminal is a window where you type commands.
- Press Ctrl and the ` key together. The ` key is just under Esc.
- Or: click Terminal at the top of the screen, then New Terminal.
- It opens at the bottom of VS Code, already inside your project folder.

**Turn on Python's tools**
- Do this every time you open a new terminal.
- Type this and press Enter:

      source .venv/bin/activate

- You will now see (.venv) at the start of the line. This means Python can find pandas, yfinance and matplotlib.

**Run a Python file**
- Type `python`, a space, and then where the file is. For example:

      python Src/baseline_agent.py

- Press Enter.
- If you see red error text, copy all of it and paste it to Claude.

**Commit and push**
- "Commit" means save a snapshot of your project. "Push" means send that snapshot to GitHub.
- Click the Source Control icon on the left side of VS Code. It looks like a branch with dots on it.
- Type a short message in the box that says what you did, for example: Section 0: diary and log checks
- Click Commit. If it asks "stage all changes?", click Yes.
- Click Sync Changes. This is the push.

**Tick off a task**
- Change `- [ ]` at the start of the task to `- [x]`.
- Select the whole task line. Press Cmd+X to cut it.
- Click under the "Done" heading. Press Cmd+V to paste it.
- Add the date at the end, for example (2026-10-16).
- Save the file.

**Ask Claude to do a task**
- Type what you want, for example: Do section 1: create requirements.txt
- Claude explains its plan. Read it. Ask about anything you don't understand.
- When you are happy with the plan, type: go
- After Claude writes the file, read Claude's explanation. Check the result yourself.

---

## Done

- Project folders, CLAUDE.md, .venv, .gitignore (2026-10-11)
- get_data.py makes Data/SPY.csv (2026-10-11)
- plot_prices.py makes Results/spy_prices.png (2026-10-12)
- baseline_agent.py tested on 5 dates (2026-10-12)
- First commit: "Day 1: data pipeline and baseline agent" (2026-10-14)
- Research question and project brief written (2026-10-15)

- [x] You: Check for a green square on your GitHub profile
  - On github.com, click your profile picture at the top right, then click Your profile.
  - Scroll down to the grid of little squares. Look for a green square on 14 October.
  - If your project is private and there is no green square: click "Contribution settings" just above the grid, and tick "Private contributions".
  - It can take a few minutes to show up. If it is still missing after a day, tell Claude.

- [x] You: Send the Day 1 commit to GitHub
  - Your computer has the Day 1 snapshot, but GitHub does not have it yet.
  - Click the Source Control icon, then click Sync Changes.
  - If it asks you to sign in to GitHub, say yes.
  - To check: go to github.com/roanhutchinson/Project.YSTE. You should see "Day 1: data pipeline and baseline agent" near the top.

- [x] You: Start your diary
  - Open the file called `diary`. It is in the main project folder and is empty right now.
  - Write one line: the date, what you did, and anything that confused you. For example:

        2026-10-16 - Sent Day 1 to GitHub. Confused: what "adjusted close" means.

  - Save it. From now on, add one line every time you work on the project.

- [x] You: Check 3 prices against Yahoo Finance
  - Open Data/SPY.csv.
  - Press Cmd+F and search for a date, for example 2008-10-15. Write down the price next to it.
  - In your web browser, go to finance.yahoo.com/quote/SPY/history
  - Change the time period so it includes your date. Find that date's row. Look at the "Adj Close" number.
  - The two numbers should be almost the same. A few cents different is normal. A big difference means something is wrong, so tell Claude.
  - Do this for 3 dates that are far apart, for example one in 2005, one in 2008 and one in 2024.
  - Write what you found in your diary.

- [x] Think: Check your paper guesses against the baseline agent
  - Find the paper where you guessed 1 or 0 for the 5 test dates.
  - Open the terminal and turn on Python's tools.
  - Type this and press Enter:

        python Src/baseline_agent.py

  - It prints a table. The last column says 1 (own SPY) or 0 (hold cash) for each date.
  - Compare it with your guesses. Write one line in your diary, for example: "I got 4 out of 5 right. I got 2009-03-09 wrong because..."

- [x] You: Fill in every "What I checked" line in AI_USE_LOG.md
  - Open AI_USE_LOG.md. Find every place that says (fill in).
  - Replace each one with what you did to check that piece of work. For example: "Opened Data/SPY.csv. It has 5033 rows. 3 prices matched Yahoo."
  - If you did not check something, write "Not checked". Being honest here matters to the judges.

- [x] You: Tick off Section 0, then commit and push

- [x] Claude: Put the project brief into CLAUDE.md
  - This means Claude reads your project rules at the start of every session.
  - First, Claude needs the brief. It is not saved in the project folder. Paste it to Claude, or tell Claude where it is.

- [x] Claude: Create a docs folder with 3 files
  - PROJECT_BRIEF.md: what your project is about.
  - METRICS.md: the exact formulas for each score.
  - PROTOCOL.md: the rules of your experiment, written down before you test anything. Like a recipe you are not allowed to change halfway through.

- [x] Claude: Create an empty folder called `locked`
  - Frozen files go here. No one is allowed to change them, not even Claude.

- [x] Claude: Add a "What I changed" line to the AI_USE_LOG.md entries
  - This is where you write down any changes you made to Claude's work.

- [x] Claude: Create requirements.txt
  - This is a list of the exact Python tools your project uses, and their versions. It means anyone can run your project and get the same results.

- [x] Claude: Write a proper README.md
  - This is the front page people see on GitHub. Right now it only says "Project.YSTE".
  - It explains what your project is and how to run it. Judges may read it first.

- [x] Think: Read CLAUDE.md from top to bottom
  - Open CLAUDE.md and read every line.
  - Write down any word you don't understand. Ask Claude what it means.

- [x] You (coding): Change the title of the chart
  - Open Src/plot_prices.py. Go to line 17.
  - Change only the words inside the quote marks. Keep the quote marks.
  - Save. Run `python Src/plot_prices.py` in the terminal.
  - Open Results/spy_prices.png and check that it shows your new title.

- [x] You (coding): Add a 6th test date to baseline_agent.py
  - Open Src/baseline_agent.py. Go to line 28.
  - Just before the `]`, add a comma and a new date in quote marks, for example: , "2022-06-16"
  - Before you run it, write your guess (1 or 0) on paper.
  - Save and run it. Was your guess right?

- [x] You (coding): Try 10 and 30 days instead of 20 and 50
  - Open Src/baseline_agent.py. Go to lines 7 and 8.
  - Change 20 to 10, and 50 to 30. Save and run it.
  - Write in your diary which answers changed.
  - Then change them back to 20 and 50. Save and run it again to make sure you get the old answers.
  - Why change them back? Picking the numbers that happen to work best on your data is a kind of cheating, called "tuning". This task is only for learning.


- [x] You (coding): Download QQQ and EFA (2026-11-16)
  - Open Src/get_data.py. Go to line 7. It says TICKER = "SPY".
  - Change "SPY" to "QQQ". Keep the quote marks. Save and run `python Src/get_data.py`. It makes Data/QQQ.csv.
  - Do the same with "EFA". It makes Data/EFA.csv.
  - Change it back to "SPY" and save. Don't run it again: that would download SPY again and replace the copy you checked.
  - Check 3 prices in each new file against Yahoo Finance, the same way you did for SPY. Write what you found in your diary.
  - When you do the lock task below, lock Data/QQQ.csv and Data/EFA.csv too, one per line.
---

## Section 0: Quick jobs (no coding)

---

## Section 1: Set up the rules

---

## Section 2: Understand the code you already have (your first coding)

- [ ] Think: Explain get_data.py in your own words
  - Open Src/get_data.py. It is only 29 lines long.
  - Answer three questions: What does it download? For which dates? Where does it save it?
  - Open THINGS_I_UNDERSTAND.md. Type the heading `## get_data.py`. Write 3 to 5 sentences in your own words. Don't copy Claude's words.
  - Ask Claude to check what you wrote.

- [ ] Think: Explain `decide()` in your own words
  - Open Src/baseline_agent.py. The `decide()` function is on lines 16 to 23.
  - In THINGS_I_UNDERSTAND.md, type the heading `## decide()`. Write a few sentences about what it does.

---

## Section 3: Your decisions

For each one, write your choice and a one-line reason in docs/PROTOCOL.md. Ask Claude to explain any of them.

- [ ] You: Which shares to test: only SPY, or a group of several?
  - More shares gives stronger proof, but means more work and cost.

- [ ] You: Time windows: when each one starts, how long it is, and how far apart they are
  - A window is a chunk of time you test in. For example: "1 year long, one starting every January from 2006 to 2023".

- [ ] You: Which window to keep back until the end
  - You don't look at this window until the very end. It works like a final exam.

- [ ] You: How often the AI makes a decision: every day or every week
  - Every day is about 252 AI calls per year of data. Every week is about 52.
  - The team of 4 AIs needs 4 times as many calls.

- [ ] You: The trading fee
  - This is the cost you pay every time you switch between SPY and cash. Right now it is 0.1%.

- [ ] You: Why the baseline agent uses 20 and 50 days
  - A judge will ask, so write your reason down.
  - 20 and 50 is a common rule used by traders. Research mostly studies longer averages, like 50 and 200 days (called the "golden cross").
  - Either is fine. What matters is that you choose now, before you see any results.
  - If you switch, you only change the two numbers on lines 7 and 8 of baseline_agent.py.

- [ ] You: Your main score and your main test
  - Pick ONE score to judge by (for example, the Sharpe ratio) and ONE maths test.
  - You pick them now so you can't choose whichever one looks best later.

- [ ] You: Which AI model and version to use
  - Write down the exact name, so the same model is used the whole way through.

- [ ] You: Will the "identical voting" test be in the first run?
  - In this test, all 4 AIs get the same instructions. It shows whether the different roles matter, or just having 4 votes.

- [ ] You: Should the AI see the real dates and the name SPY?
  - The AI may remember the 2008 crash from what it learned. Showing "Day 1, Day 2..." and hiding the name is fairer.

- [ ] You: How many past days of prices the AI sees each time
  - For example, the last 60 days. More days gives the AI more to go on, but makes every call cost more.
  - This matters for your recency bias score, which measures how much the AI copies the last few days.

- [ ] You: Does the AI know whether it currently holds the stock or cash?
  - Every day starts fresh. The AI doesn't remember yesterday unless the message tells it, for example "You currently hold the stock".
  - Give the single agent and the team the same answer, so the test is fair.

- [ ] You: The order the team talks in, and what each AI sees
  - A suggestion: analyst, then risk manager, then contrarian, then portfolio manager.
  - Each AI sees the price summary and the answers of the AIs before it. The contrarian goes third, so it has something to argue against. The portfolio manager goes last and makes the final decision.
  - The identical voting test must use exactly the same order. Only the instructions change.

- [ ] You: How many times to repeat each AI run
  - The AI can give different answers to the same question, and there is no way to switch that off.
  - Repeating each run, for example 3 times, shows how much the results change. But 3 runs cost 3 times as much.

- [ ] You: Commit PROTOCOL.md before you run any AI
  - The date on GitHub proves you made your rules before you saw any results.

---

## Section 4: The backtest engine

The backtest engine replays the past day by day, and lets a decider pretend to trade.

- [ ] Think: Guess on paper: if you bought SPY and held it through 2008 and 2009, would $10,000 end up above or below $10,000?

- [ ] Claude: Explain the plan for backtest_engine.py. You type "go" if you agree.

- [ ] Claude: Write `run_backtest()`
  - It goes through the past one day at a time. It earns the NEXT day's change in price. It charges a fee every time the decision switches.

- [ ] You (coding): Write `always_buy(past_prices)`
  - It is a function that ignores the prices and always gives back 1.
  - Look at the first line of `decide()` (line 16 of baseline_agent.py) to see how a function starts. It only needs 2 lines.

- [ ] You (coding): Write `always_hold_cash(past_prices)`
  - The same, but it always gives back 0.

- [ ] Claude: Check that always_buy gives exactly the same result as buying and holding

- [ ] Think: Explain in 2 sentences why we earn the NEXT day's change, not today's
  - Hint: if you decide using today's closing price, could you really have bought at that price?

- [ ] Claude: Add the "look-ahead alarm"
  - If a decider is ever shown prices from the future, the program stops and shows a clear error.

- [ ] You (coding): Write a "cheating" decider that peeks at tomorrow's price
  - Claude gives you hints only.

- [ ] Claude: Write test_cheating.py
  - It proves that the alarm catches your cheating decider.

- [ ] You: Lock Data/SPY.csv
  - Open CLAUDE.md. Under the LOCKED heading, find the line "(No files locked yet. Add one file path per line.)".
  - Replace it with: Data/SPY.csv
  - Save, then commit and push. Now Claude is not allowed to change that file.
  - Why: prices from Yahoo can change slightly if you download them again. Locking keeps your copy the same.

---

## Section 5: Scores (metrics)

- [ ] You: Write your recency bias formula in docs/METRICS.md
  - Recency bias: how much the AI just copies what happened in the last few days.
  - Write what you mean in words first, then turn it into a formula. Claude can suggest ideas, but you choose.

- [ ] You: Write your herding bias formula in docs/METRICS.md
  - Herding bias: how much the AIs just copy each other or follow the crowd.
  - Same steps as above.

- [ ] Think: Work out the "max drawdown" on paper for the prices 100, 120, 90, 110, 80
  - Go through the prices one at a time. Keep track of the highest price so far.
  - At each price, work out the drop: (highest so far minus this price) divided by highest so far.
  - The biggest drop is the max drawdown.

- [ ] Claude: Explain the plan for metrics.py. You type "go" if you agree.

- [ ] Claude: Write `sharpe()` and `max_drawdown()`

- [ ] You (coding): Write `turnover()` yourself
  - It counts how many times the decision switches between 0 and 1.
  - Claude gives you hints only.

- [ ] Claude: Write `recency()` and `herding()` so they match your formulas exactly

- [ ] Claude: Test every score on tiny made-up numbers where we already know the right answer

- [ ] Think: Explain why the Sharpe ratio is multiplied by the square root of 252
  - Hint: the stock market is open about 252 days a year.

---

## Section 6: Baseline vs buying and holding

- [ ] Think: Guess: does the baseline agent beat buying and holding in 2008 and 2009?

- [ ] Claude: Run the baseline agent through the backtest engine for 2008 and 2009

- [ ] Claude: Write compare_results.py
  - It prints a table of results and saves a chart to Results/2008_baseline_vs_hold.png.

- [ ] Think: Find the lowest point for buying and holding on the chart
  - Write 2 sentences in THINGS_I_UNDERSTAND.md: which one did better, and why?

---

## Section 7: The random decider

- [ ] Think: Explain in 1 sentence why you need a random decider
  - Hint: what if someone flipping a coin does just as well as your AI?

- [ ] Claude: Build the random decider
  - It uses a "seed". A seed is a number that makes the random choices come out the same every time you run it.
  - It switches about as often as the baseline agent, so the comparison is fair.

- [ ] You (coding): Change the seed and run it again
  - For example, change 42 to 7. Run it again and write down how much the result changes.

---

## Section 8: The AI agents

- [ ] Claude: Rebuild .venv on Python 3.15
  - Your .venv uses Python 3.9. The AI package (anthropic) won't install on 3.9.
  - Claude explains the plan first. It makes a new .venv with Python 3.15, installs everything again plus the AI package, and updates requirements.txt.
  - Check: run `python Src/baseline_agent.py`. You should get the same answers as before.
  - You still turn on Python's tools the same way: `source .venv/bin/activate`

- [ ] You: Get an API key and put it in a file called .env
  - An API key is a secret password that lets your code talk to the AI. Using it costs money.
  - You must be 18 or older to make an account at console.anthropic.com, so a parent or teacher may need to set it up and add payment.
  - In the console, click API Keys, then Create Key. Copy the key.
  - In VS Code, make a new file in the main project folder. Name it exactly `.env` (with the dot at the start).
  - Type ANTHROPIC_API_KEY= and paste your key straight after the = sign. Save.
  - Check: .env should NOT show up in Source Control. Your .gitignore file already keeps it off GitHub.
  - Never paste the key to Claude or anyone else.

- [ ] Claude: Build a "run record" helper
  - Every time the AI runs, it saves exactly which model and settings were used, and the date.

- [ ] Claude: Write ask_agent.py
  - It holds one function, `ask_agent()`. It sends one message to the AI and gets back a vote (1 or 0) and a short reason, always in the same format.
  - It also deals with errors and saves everything in the run record.
  - The single agent and the team both use it, so they are tested in exactly the same way.

- [ ] You: Write the instructions for the single AI agent
  - These are plain English instructions that tell the AI what its job is.

- [ ] You: Freeze those instructions
  - Save them in the `locked` folder. Add the file's path under LOCKED in CLAUDE.md. Commit and push.

- [ ] You: Record and upload the progress video by 5 Dec
  - Do this by 5 December, even if you haven't reached this task yet. Show whatever is working.
  - docs/ROADMAP.md lists what the video can show.

- [ ] Claude: Write single_agent.py and run it on 3 test windows

- [ ] You: Write instructions for the 4 team roles
  - The roles are: analyst, risk manager, contrarian (someone who argues the opposite) and portfolio manager (the one who makes the final decision).

- [ ] You: Freeze the 4 role instructions
  - Same steps as before.

- [ ] You (coding): Write `team_decide(past_prices)` in multi_agent.py
  - It uses `ask_agent()` 4 times, in the order you chose in Section 3. Each AI gets the same price summary as the single agent, plus the answers of the AIs before it.
  - It gives back the portfolio manager's final vote, 1 or 0, just like `decide()` in the baseline agent.
  - Claude gives you hints only.

- [ ] Claude: Check your `team_decide()`, then run the team on the same 3 test windows

- [ ] Claude: Build the identical voting test (only if you chose it in Section 3)

- [ ] Claude: Work out how much the full run will cost before starting it

---

## Section 9: The full run and the maths

- [ ] Claude: Run every version on every window
  - The window you kept back only runs when you say so.

- [ ] Claude: Run the Wilcoxon tests
  - These test whether one version really did better than another, or whether it was just luck.

- [ ] Claude: Work out the bootstrap confidence ranges
  - These show how sure you can be about each result.

- [ ] Think: Explain each test in 1 sentence in THINGS_I_UNDERSTAND.md

- [ ] You: Decide what the results mean
  - If the AI did not beat the simple methods, that is still a real result. Report it honestly.

- [ ] You: Write up the project

---

## Locked files (do not change)

- Nothing locked yet.
- The real locked list is in CLAUDE.md under the LOCKED heading.
