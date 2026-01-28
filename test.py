def add (m,e):
    return m + e

def subtract(m,e):
    return m - e

def multiply(m,e):
    return m*e 

def divide(m,e):
    return m/e

print("Select operation")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

while True:
    option= input("Enter your preferred mathemathical choice: ")

    if choice in ('1','2', '3', '4'):
        try:
            number1 = float(input("Enter the first number: "))
            number2: float(input("Enter second number:  "))
        except ValueError:
            print("Pls insert a number, without commas or cspecial characters!!!")
            continue 

        if option == '1':
            print(add(number1, number2))

        elif option == '2':
            print(subtract(number1, number2))

        elif option == '3':
            print(multiply(number1, number2))

        elif option == '4': 
            print(divide(number1, number2))

        else: 
            print ("Salir")

        
        # check if user wants another calculation
        # break the while loop if answer is no
        next_calculation = input("Let's do next calculation? (yes/no): ")
        if next_calculation == "yes": 
            continue 
        if next_calculation == "no":
          break
    else:
        print("Invalid Input")