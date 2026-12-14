n = int(input("Enter n: "))

i = 1

while i <= n:
    spaces = " " * (n - i)
    stars = "⭐" * i

    print(spaces + stars)

    i = i + 1

i = n - 1

while i >= 1:
    spaces = " " * (n - i)
    stars = "⭐" * i

    print(spaces + stars)

    i = i - 1
