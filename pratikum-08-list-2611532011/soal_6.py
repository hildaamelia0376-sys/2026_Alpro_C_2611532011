LAST_DIGIT = 1  # change to the last digit of your NIM
daily_limit = 30000 + LAST_DIGIT * 1000
expenses = []
# Write your code below
for i in range(7):
    expense = int(input("Day {}: ".format(i + 1)))
    expenses.append(expense)

data = [31500, 42000, 33500, 36500, 29000, 38500, 34500]
total = 0
highest = data[0]
highest_day = 1
days_above_limit = 0

for j in range(len(data)):
    if data[j] > highest:
         highest = data[j]
         highest_day = j + 1
    total += data[j]
    if data[j] > daily_limit:
        days_above_limit += 1

print("Daily limit: ", daily_limit)
print("Total: ", total)
print("Average: ", total / len(data))
print("Highest: day {} ({})".format(highest_day, highest))
print("Days above limit: ", days_above_limit)