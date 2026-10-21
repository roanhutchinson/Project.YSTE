# AI Use Log

## 2026-10-11

- **What I asked:** Create CLAUDE.md with 5 working rules, create an empty THINGS_I_UNDERSTAND.md, and set up a Python virtual environment (.venv) with pandas, yfinance and matplotlib.
- **What Claude wrote:** CLAUDE.md (rules, folder list, empty LOCKED section), THINGS_I_UNDERSTAND.md (empty), this log. Ran terminal commands to create .venv and install pandas 2.3.3, yfinance 1.2.0, matplotlib 3.9.4.
- **What I checked:** (fill in)

## 2026-10-11

- **What I asked:** Write Src/get_data.py to download daily SPY prices (2005-01-01 to 2025-01-01) with yfinance, keep Date and Close, save to Data/SPY.csv, and print the row count, first 3 rows and last 3 rows. Chose adjusted close.
- **What Claude wrote:** Src/get_data.py (about 30 lines). Ran it: saved Data/SPY.csv with 5033 rows, from 2005-01-03 to 2024-12-31.
- **What I checked:** (fill in)

## 2026-10-11

- **What I asked:** Make a Tasks folder with a to-do list I can tick off, with a To do section and a Done section, and fill it with my next tasks.
- **What Claude wrote:** Tasks/TO_DO.md (6 tasks to do, 2 already done, with how-to instructions at the top). Added the Tasks/ folder to the Folders list in CLAUDE.md.
- **What I checked:** (fill in)

## 2026-10-12

- **What I asked:** Create TODO.md in the project root with my exact text: Done list, Up next tasks (baseline agent → backtest engine → look-ahead check → cheating test → metrics → comparison), Locked section, and Manual checks.
- **What Claude wrote:** TODO.md, copied word for word. Flagged that plot_prices.py / Results/spy_prices.png are listed as done but do not exist yet.
- **What I checked:** (fill in)

## 2026-10-12

- **What I asked:** Fix three problems in TODO.md: plot_prices.py was listed as done but doesn't exist; there were two to-do lists; the backtest check said € instead of $.
- **What Claude wrote:** Moved plot_prices.py to the top of "Up next" and marked the .gitignore rename as done. Added a "My own jobs" section with the leftover tasks from Tasks/TO_DO.md, then deleted the Tasks folder. Changed €10,000 to $10,000. Updated the CLAUDE.md folder list to point to TODO.md.
- **What I checked:** (fill in)

## 2026-10-12

- **What I asked:** Write Src/plot_prices.py (line chart of SPY close saved to Results/spy_prices.png) and Src/baseline_agent.py (decide(past_prices) returns 1 if 20-day moving average > 50-day moving average, else 0; test on 5 dates).
- **What Claude wrote:** Src/plot_prices.py (about 25 lines). Ran it: saved Results/spy_prices.png. Src/baseline_agent.py (about 35 lines). Ran it on 2007-06-01, 2008-10-15, 2009-03-09, 2009-08-03 and 2020-03-23 and printed both averages and the decision for each.
- **What I checked:** (fill in — did my paper predictions match?)

## 2026-10-14

- **What I asked:** Commit everything to git ("Day 1: data pipeline and baseline agent"), explain how to push to GitHub so it shows as a contribution, and explain my next steps.
- **What Claude wrote:** Git commit cca731c with all project files (.venv correctly left out). Push instructions and a plain-English explanation of the next steps in TODO.md.
- **What I checked:** (fill in — did the green square appear on my GitHub profile?)

## 2026-10-15

- **What I asked:** Rewrite TODO.md with shorter, simpler tasks covering the same work plus every improvement Claude could find, with some coding for me and understanding checks throughout.
- **What Claude wrote:** New TODO.md: 10 sections following the brief's build order, tasks marked 👤 (me), 🤖 (Claude) or 🧠 (understanding check). Added improvements: requirements.txt, README, pre-registration commit, decision frequency / API cost, hiding dates from the AI, locking SPY.csv, fixed random seed, tiny-number metric tests.
- **What I checked:** (fill in)

## 2026-10-16

- **What I asked:** Explain TODO.md: list everything in the order I should do it, and explain how to do even the simplest steps.
- **What Claude wrote:** A step-by-step walkthrough in the chat (no files changed apart from this log entry). Noticed the Day 1 commit isn't on GitHub yet and that the project brief isn't saved in the project folder.
- **What I checked:** (fill in)

## 2026-10-16

- **What I asked:** Put the step-by-step guide into TODO.md, in the simplest language, with no emojis.
- **What Claude wrote:** Rewrote TODO.md: a "How to do the basic things" section (opening files, saving, the terminal, running Python, commit and push, ticking off tasks, asking Claude), then every task in order, each with how-to steps underneath. Tasks are labelled You, Claude or Think instead of emojis. No tasks were ticked off, and the Done list is unchanged.
- **What I checked:** (fill in)

## 2026-10-21

- **What I asked:** A full summary of my project progress, and a plan for 15:00 to 20:00 tonight (including GitHub uploads) that I can import into Google Calendar.
- **What Claude wrote:** A progress summary in the chat. A calendar file, ~/Downloads/YSTE_evening_2026-10-21.ics, with 12 time blocks (4 GitHub uploads, 2 breaks), made by a small script outside the project folder. No project files changed apart from this log entry.
- **What I checked:** (fill in)
