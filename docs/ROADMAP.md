# Roadmap

From now until the exhibition.

## At a glance

| Date | Milestone |
|---|---|
| 14 Oct 2026    | 0. Data and baseline (done)   |
| 15 Nov 2026    | 1-2. Sections 0 to 3          |
| 22 Nov 2026    | 3. Backtest engine            |
| 29 Nov 2026    | 4. Scores and first result    |
| 4 Dec 2026     | Video ready                   |
| **5 Dec 2026** | **Upload the progress video** |
| 13 Dec 2026    | 5. AI agents on 3 windows     |
| 20 Dec 2026    | 6. Full run and statistics    |
| 3 Jan 2027     | 7. Write-up and poster        |
| Early Jan 2027 | 8. Exhibition.                |

## Done when

### 0. Data and baseline (14 Oct 2026, done)

- SPY.csv downloaded, 2005 to 2024
- Price chart made
- Baseline agent works

### 1-2. Sections 0 to 3 (15 Nov 2026)

- README and docs folder made
- PROTOCOL.md, with my reasons, on GitHub

### 3. Backtest engine (22 Nov 2026)

- The engine runs
- The look-ahead alarm catches the cheating decider
- QQQ and EFA downloaded and checked
- All 3 price files locked

### 4. Scores and first result (29 Nov 2026)

- Chart of the baseline against buy and hold for 2008-09
- **API key sorted with an adult**

### Video ready (4 Dec 2026)

- Random decider done
- `ask_agent.py` works
- Single-agent instructions frozen
- One real AI decision recorded
- Video recorded, ready to upload on **5 Dec**

### 5. AI agents on 3 windows (13 Dec 2026)

- `team_decide()` works
- Single agent and team run on 3 test windows
- Cost of the full run worked out

### 6. Full run and statistics (20 Dec 2026)

- Every decider run on every window
- Wilcoxon tests and bootstrap ranges done
- Results frozen

### 7. Write-up and poster (3 Jan 2027)

- The kept-back 2024 windows run last, and reported honestly
- Write-up and poster finished

### 8. Exhibition (early Jan 2027)

- Ready for the judges

## What the 5 December video can show

- The GitHub timeline, and PROTOCOL.md saved before any results.
- The backtest engine running.
- The chart of the baseline against buy and hold.
- The look-ahead alarm catching a decider that cheats.
- One AI agent's vote and its reason.

## If I fall behind

The two easy cuts are already made: there is no "identical voting" test, and the AI decides every week, not every day. If I still fall behind:

1. Run everything on SPY first, and add QQQ and EFA afterwards.
2. Write any cut in the change table at the bottom of docs/PROTOCOL.md, before the full run.
