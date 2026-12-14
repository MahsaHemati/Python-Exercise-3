n = int(input("Enter n: "))

i = 1

while i <= n:
    spaces = " " * (n - i)
    stars = "⭐" * i

    print(spaces + stars)

    i = i + 1
