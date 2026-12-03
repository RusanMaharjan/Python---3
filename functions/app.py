from functions import add, sub, mul, div

def calculator():
    print('Calculator')
    print('1. Addition')
    print('2. Subtraction')
    print('3. Multiplication')
    print('4. Division')
    print('5. Exit Program')

    while True:
        choice = int(input('Enter your calculation choice: '))

        if choice not in [1, 2, 3, 4, 5]:
            print('Invalid Input.')
            continue
        
        if choice == 5:
            print('Exit Program.')
            break
            
        num1 = float(input('Enter first number: '))
        num2 = float(input('Enter second number: '))
    
        if choice == 1:
            print(add(num1, num2))
        elif choice == 2:
            print(sub(num1, num2))
        elif choice == 3:
            print(mul(num1, num2))
        else:
            print(div(num1, num2))