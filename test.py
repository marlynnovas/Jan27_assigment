#MarlynNovas & EmirethSoto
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

    if option in ('1','2', '3', '4'):
        try:
            number1 = float(input("Enter the first number: "))
            number2= float(input("Enter second number:  "))
        except ValueError:
            print("Pls insert a number, without commas or special characters!!!")
            continue 

        if option == '1':
            print("Resultado", add(number1, number2))

        elif option == '2':
            print("Resultado", subtract(number1, number2))

        elif option == '3':
            print("Resultado", multiply(number1, number2))

        elif option == '4':
            print("Resultado", divide(number1, number2))

        
        next_calculation = input("Let's do next calculation? (yes/no): ")
        if next_calculation == "no":
          break
        else:
            print("Please choose 1, 2, 3, or 4.")
