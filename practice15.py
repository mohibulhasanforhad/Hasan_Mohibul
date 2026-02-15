total = 0
count = 0

while True:
    num = int(input("Enter number: "))
    if num == 0:
        break
    total = total + num
    count = count + 1

print("Average:", total / count)