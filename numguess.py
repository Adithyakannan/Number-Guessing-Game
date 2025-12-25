#Number guessing game 
Num = int(8)
n = int(input("Enter a number between 1 and 100:"))
if (n>Num):
    print("The number is too high ")
elif(n==Num):
    print("congratulations you guessed the correct number")
else:
    print("The number is too low")