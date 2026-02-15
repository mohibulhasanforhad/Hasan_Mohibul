secret = 7
guess = int(input("guess the number:"))
while guess == secret:
    print ("you win")
    break
else:
     print("wrong guess")