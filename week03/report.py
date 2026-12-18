daily_pages = [12, 8, 15, 6]
goal = 10
days_met = 0

for pages in daily_pages:
    if pages >= goal:
        days_met = days_met + 1

print("Daily goal:", goal)
print("Days at or above goal:", days_met)
