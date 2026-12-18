# Did you reach your goal?

You can now add up a week’s reading. But one long reading session and several short ones could give the same total. This week you’ll count how many days you read at least 10 pages.

## Trace the loop

Save **report.py** in your practice folder. Read the file once before running it.

- `days_met = 0` starts a counter.
- `for pages in daily_pages:` takes one number at a time from the list. Python repeats the indented lines for each number.
- `if pages >= goal:` checks whether that day’s number is greater than or equal to the goal.
- `days_met = days_met + 1` increases the counter by one. Its extra indentation puts it inside the condition.

Draw three columns on paper for the page count, whether it meets the goal and the running counter. Fill in one row for each of the four days. Then check your last row against the program.

```sh
python3 report.py
```

The final `print` lines sit outside the loop. Why does that matter?

## Test the boundary

Add a fifth day with exactly 10 pages. Predict how the counter will change and run the file again. Now replace `>=` with `>` and compare the results. Which version matches the phrase “at least”?

## Your seven-day report

Choose a daily goal and seven page counts. Include one day below the goal, one exactly at it and one above it. Use the comparison that counts days exactly at the goal.

Add a line to display the total number of pages, using the function from Week 2. Check both the total and the number of successful days by hand. Show someone your report and explain one decision the program made.

Tick your milestones in **Progress**. If you’re stuck, ask Chat for one hint about the line that confused you.
