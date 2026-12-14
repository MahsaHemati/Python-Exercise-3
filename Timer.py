import time

seconds = int(input("Enter the number of seconds: "))


while seconds > 0:
    print(seconds, "seconds remain ")
    time.sleep(1)
    seconds = seconds - 1

print("Time's up")
