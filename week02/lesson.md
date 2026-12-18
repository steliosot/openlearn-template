# Track several days

Last week you recorded a single reading session. Now imagine you read 12 pages on Monday, 8 on Tuesday and 15 on Wednesday. How many pages did you read altogether?

## Store the numbers

Open **pages.py** and save a copy in your practice folder. The first line creates a **list**. Square brackets hold the items in order, and commas separate them.

```python
pages = [12, 8, 15]
```

Python counts positions from zero. The expression `pages[0]` gets Monday’s value. Which position would you use for Wednesday?

## Check the total

Add the three numbers on paper. In Terminal, go to your practice folder and run the program.

```sh
python3 pages.py
```

Check the first day and the total against your notes. The function `sum(pages)` adds all the numbers in the list.

## Add Thursday

You read 6 more pages. The line `pages.append(6)` adds a new item to the end of the list. Insert it on a line of its own before the program prints the total.

Save and run again. How much did the total change? What stayed the same?

**Try a variation.** Move the new line below both print statements. Predict the output before you run the program. If the total surprises you, trace the lines from top to bottom and write down the list at each step.

When you can explain what happened, update **Progress**.
