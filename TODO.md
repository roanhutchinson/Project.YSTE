# YSTE To-Do List: Agents vs. Analysts

**Next time, start here:** do "Tonight" below. Then follow docs/WEEK_PLAN.md.

## Tonight (Wed 16 Dec, 30 minutes)

Do these in order. Each one unblocks Claude for tomorrow.

- [ ] You (2 min): Commit and push. Nothing has been saved to GitHub since 5 Dec. See "Commit and push" below.
- [ ] You (5 min): Fill in the 2 blanks in locked/multi_agent.md
  - Line 7, the analyst's "Focus on: ___". What should the analyst look at in the prices?
  - Line 11, the risk manager's "Your role: ___". What is their job on the team?
- [ ] Think (3 min): Read your portfolio manager's last line: "you should not try to switch the vote already determined by the others". Keep it (the PM follows the majority, so herding is built in on purpose), or change it (the PM decides freely). Either is fine. Pick one on purpose.
- [ ] You (3 min): Freeze the team file: add `locked/multi_agent.md` on a new line under LOCKED in CLAUDE.md. After this nobody changes it, not even you.
- [ ] You (coding, 15 min): Write `turnover(positions)` in Src/metrics.py, where it says "turnover() goes here"
  - It gets a list of positions, one per day, like [0, 1, 1, 0, 1]. It returns how many times the position switches.
  - The window starts in cash (0), so a 1 on the first day counts as a switch (see METRICS.md).
  - Check it on paper first: [0, 1, 1, 0, 1] has 3 switches, [1, 1, 1] has 1, [0, 0] has 0.
  - Hint: keep a "previous" value that starts at 0, and go through the list one by one.
  - Test it: `python Src/metrics.py` won't print anything, so ask Claude to add your 3 examples to test_metrics.py.
- [ ] You (2 min): Commit and push again.

If you have time left over, start `team_decide()` in Src/multi_agent.py (the hints are inside).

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

- [x] Think: Explain get_data.py in your own words (2026-11-16)
- [x] Think: Explain `decide()` in your own words, under `## baseline_agent.py` in THINGS_I_UNDERSTAND.md (2026-11-16)
- [x] You: All 15 Section 3 decisions, with reasons, in docs/PROTOCOL.md (2026-11-16)
- [x] You: Commit PROTOCOL.md before you run any AI (de30a98, 2026-11-16)
- [x] Claude: Explain the plan for backtest_engine.py (2026-11-16)
- [x] Claude: Write `run_backtest()` in Src/backtest_engine.py (2026-11-16)
- [x] You (coding): Write `always_buy(past_prices)` in Src/simple_deciders.py (2026-11-16)
- [x] You (coding): Write `always_hold_cash(past_prices)` in Src/simple_deciders.py (2026-11-16)
- [x] You: Lock Data/SPY.csv, Data/QQQ.csv and Data/EFA.csv in CLAUDE.md (2026-11-16)

- [x] Think: Guess on paper: if you bought SPY and held it through 2008 and 2009, would $10,000 end up above or below $10,000?

- [x] Claude: Check that always_buy gives exactly the same result as buying and holding

- [x] Claude: Run the baseline agent through the backtest engine for 2008 and 2009 (all 108 test windows, saved in Results/baseline/, 2026-11-21)
- [x] Claude: Rebuild .venv on Python 3.15 (Python 3.15.0, baseline gives the same 6 answers, 2026-11-21)
- [x] Claude: Build a "run record" helper (Src/run_record.py, 2026-11-21)
- [x] Claude: Write ask_agent.py (dry run works; a real call is not tested yet, because there is no .env key, 2026-11-21)
- [x] You: Write the instructions for the single AI agent (locked/single_agent.md, 2026-11-21)
- [x] You: Freeze those instructions (under LOCKED in CLAUDE.md, e6310f9, 2026-11-21)
- [x] You: Recheck 3 EFA prices against Yahoo's EFA page (the first check used the QQQ table)
  - 2005-06-15 (28.17), 2012-06-11 (31.03), 2024-06-14 (72.98). Use the Adj Close column.
  - A few cents off is fine. Write what you found in your diary.
- [x] You: Sign in to the Claude API with the ant CLI
  - This lets your code talk to the AI. Using it costs money.
  - In the console (console.anthropic.com), choose "Your own machine" and follow its steps.
  - In the terminal, run `ant auth login` and approve it in the browser.
  - Check: run `ant auth status`. It should show a line marked (active).
  - No .env file and no key to copy. If you ever do use a key, never paste it to Claude or anyone else.

---

---

## Section 0: Quick jobs (no coding)

---

## Section 1: Set up the rules

---

## Section 2: Understand the code you already have (your first coding)

---

## Section 3: Your decisions

All done. See docs/PROTOCOL.md.

---

## Understanding checks

Do one of these whenever a session has time left over. They don't hold up the sections below.

How each one works:
- Write your answer in your own words in THINGS_I_UNDERSTAND.md, under a heading with the file or topic name. Don't ask any AI while you write it.
- Then ask Claude: "quiz me on" and the file or topic. Claude asks 3 questions. Answer without looking.
- Write your score in your diary, for example: "Quiz on run_record.py: 2 out of 3."
- Claude never writes these explanations for you.

**Files** (3 to 5 sentences each)

- [ ] Think: Explain backtest_engine.py
  - The questions are already waiting in THINGS_I_UNDERSTAND.md.

- [ ] Think: Explain simple_deciders.py
  - The questions are already waiting in THINGS_I_UNDERSTAND.md.

- [ ] Think: Explain run_baseline.py and save_results.py
  - What do they make, and where do they save it? Open Results/baseline/ to see.

- [ ] Think: Explain check_always_buy.py
  - What does it prove? Why would your results be wrong if that check failed?

- [ ] Think: Explain run_record.py
  - What gets written down for every AI call? Why does that help with honesty and with cost?

- [ ] Think: Explain ask_agent.py
  - What does the AI see? What shape must its reply have?
  - What do the spending cap and the "frozen" check do?

**Topics** (1 or 2 sentences each)

- [ ] Think: The moving-average crossover
  - What do the 20 and the 50 mean? When does the baseline say 1?

- [ ] Think: Look-ahead bias
  - What is it, and why does it make results look better than they really are?

- [ ] Think: The 0.1% fee and turnover
  - Why does a decider that switches a lot lose money, even if its guesses are good?

- [ ] Think: Tuning
  - Why are the 2024 windows kept back until the very end?

- [ ] Think: Tokens
  - What is the difference between input and output tokens? How is the cost of one AI call worked out?

- [ ] Think: Why each AI run is repeated 3 times
  - Hint: does the AI always give the same answer to the same question?

- [ ] Think: Control groups
  - Why do always_buy, always_hold_cash and the random decider exist?

---

## Section 4: The backtest engine

The backtest engine replays the past day by day, and lets a decider pretend to trade.

- [x] Think: Explain in 2 sentences why we earn the NEXT day's change, not today's
  - Hint: if you decide using today's closing price, could you really have bought at that price?

- [x] Claude: Add the "look-ahead alarm"
  - If a decider is ever shown prices from the future, the program stops and shows a clear error.

- [x] You (coding): Write a "cheating" decider that peeks at tomorrow's price
  - Claude gives you hints only.

- [x] Claude: Write test_cheating.py
  - It proves that the alarm catches your cheating decider.



## Section 5: Scores (metrics)

- [x] You: Write your recency bias formula in docs/METRICS.md
  - Recency bias: how much the AI just copies what happened in the last few days.
  - Write what you mean in words first, then turn it into a formula. Claude can suggest ideas, but you choose.

- [x] You: Write your herding bias formula in docs/METRICS.md
  - Herding bias: how much the AIs just copy each other or follow the crowd.
  - Same steps as above.

- [ ] Think: Work out the "max drawdown" on paper for the prices 100, 120, 90, 110, 80
  - Go through the prices one at a time. Keep track of the highest price so far.
  - At each price, work out the drop: (highest so far minus this price) divided by highest so far.
  - The biggest drop is the max drawdown.

- [x] Claude: Explain the plan for metrics.py. You type "go" if you agree.

- [x] Claude: Write `sharpe()` and `max_drawdown()`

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

- [x] You: Record and upload the progress video by 5 Dec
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
