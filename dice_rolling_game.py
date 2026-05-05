import random

while True:
    choice=input("roll the dice! (y/n): ").lower()
    if choice == "y":
        num1=random.randint(1,6)
        num2=random.randint(1,6)
        print(f'({num1},{num1})')
    elif choice == "n":
        print("thanks for playing")
        break    
    else:
        print("invalid choice")
