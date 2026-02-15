largest = None

while True:
    num = int(input("Enter number: "))
    if num == -1:
        break
    if largest is None or num > largest:
        largest = num

print("Largest number:", largest)