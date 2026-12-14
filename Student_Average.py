n = int(input("Enter number of scores: "))

total = 0
i = 0

while i < n:
    score = float(input("Enter score: "))
    total = total + score
    i = i + 1

average = total / n

print("Average:", average)