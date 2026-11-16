## get_data.py
Basically, at the start it just loads a bunch of things, then the ticker is the name if th stock. Start and end, very obv. after this, it defines prices and how to get them. Starts at start of 2005 and goes on till end of 2024. It saves the file in Data (the parent means it goes like 'up one'). All i need to change is the code for the TICKER and it downloads another one. E.g. QQQ.

## plot_prices.py
At the strat it imports things for finding files and doing tables adngraphs etc. Then at line 9 it read the SPY..csv, created from, get_data.py. At line 15, it makes a graph it goes x axis frist then y. It plots the line graph. color sets the colour of the line, in hex code. 17 through 22 is just setting labels and making it nice and readable. Btw, line 10 shows where to put the graph.


## baseline_agent.py
Important. At the start it imports things (pandas etc.) for finding files and reading tables and graphs etc. Then it defines the variables these were predecided. def defines a function. the first one gets the average of the last days prices. in the return, we can see the formula for teh moving average. then on line 16 another function starts. this is here to give us our answer of hold or sell. then 26 is a test to make sure its onyl running when i tell it to. then it finds the data. 28 is the test dates. have some ones of the market crashes in 2008 and 2020 but them i out some of my own in as well, including birthdays. 32 gets the names for the columns in the output terminal. 34 prevnts it from seeing the future. then it wokrs out the averages, then finally the date. done



## backtest_engine.py

Answer in 3-5 sentences: What does run_backtest() do, in one sentence? How often does it ask the decider (line 35)? Why does it earn the NEXT day's change (line 42)? When does it charge the fee (lines 39 and 46)?


## simple_deciders.py

Answer in 1-2 sentences: What do always_buy and always_hold_cash give back? Why are they useful (hint: control group)?
