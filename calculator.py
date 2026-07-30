print("""====================
Welcome to Hameedah's Calculator!!
====================
""")
#This defines each function and what they do.
def addition(first_number, second_number):
    return first_number + second_number

def subtraction(first_number, second_number):
    return first_number - second_number

def multiplication(first_number, second_number):
    return first_number * second_number

def division(first_number, second_number):
    return first_number / second_number

while True:
    print("""
    1. Addition
    2. Subtraction
    3. Multiplication
    4. Division
    5. Exit
    """)
    user_input = input("What operation would you like to perform?: ")
    if user_input == '5': #This ends the process.
        print("Goodbye..I hope to see you soon!!")
        break
    first_number = int(input("Enter your first number: "))
    second_number = int(input("Enter your second number: "))
    if user_input == '1': #Addition
        print(addition(first_number, second_number))
    elif user_input == '2': #Subtraction
        print(subtraction(first_number, second_number))
    elif user_input == '3': #Multiplication
        print(multiplication(first_number, second_number))
    elif user_input == '4': #Division
        if second_number == 0: #This makes sure it displays a friendly message without ending the loop
            print("Sorry, division by zero isnt acceptable")
            continue
        print(division(first_number, second_number))
    else:
        print("Invalid choice")
        print("Please choose from 1 to 5")