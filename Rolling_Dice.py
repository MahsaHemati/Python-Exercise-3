import random

target = int(input("Enter target sum (2-12): "))

total = 0

while total != target:
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    total = dice1 + dice2

    print("Rolling the dice")
    print("You rolled", dice1, "and", dice2, "Sum:", total)

print("Congratulations🎉✌️😁")
