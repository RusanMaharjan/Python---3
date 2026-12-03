# Main Program
from Functions import createAccount, findAccountByAccountNumber
from ErrorHandling import DepositAmountError, WithdrawAmountError, AccountNotFoundError

def bankApp():
    while True:
        print('Welcome to Bank Application')
        print('1. Create Account')
        print('2. Deposit Amount')
        print('3. Withdraw Amount')
        print('4. User Details')
        print('5. Exit')
        
        print('\n')
        
        choice = int(input('Enter your transaction choice: '))

        if choice == 1:
            yes_no = input('Do you want to create account (yes / no)? ').capitalize()

            if yes_no == 'Yes':
                print('Create Account')
                try:
                    createAccount()
                except DepositAmountError as dae:
                    print(f'DepositAmountError: {dae}\n')
                except ValueError as ve:
                    print(f'ValueError: {ve}\n')
            else:
                print('Continue with your transaction.')
                
        elif choice == 2:
            yes_no = input('Do you want to deposit amount (yes / no)? ').capitalize()
            
            if yes_no == 'Yes':
                print('Deposit Amount')
                acc_number = input('Enter your account number: ')

                try:
                    find_acc = findAccountByAccountNumber(acc_number)

                    if find_acc:
                        amount = int(input('Enter your deposit amount: '))
                        find_acc.depositAmount(amount)
                        
                except AccountNotFoundError as ae:
                    print(f'AccountNotFoundError: {ae}\n')
                except DepositAmountError as de:
                    print(f'DepositAmountError: {de}\n')
            else:
                print('Continue with your transaction.')

            
        elif choice == 3:
            yes_no = input('Do you want to withdraw amount (yes / no)? ').capitalize()
            
            if yes_no == 'Yes':
                print('Withdraw Amount')
                acc_number = input('Enter your account number: ')

                try:
                    find_acc = findAccountByAccountNumber(acc_number)

                    if find_acc:
                        amount = int(input('Enter your withdraw amount: '))
                        find_acc.withdrawAmount(amount)
                        
                except AccountNotFoundError as ae:
                    print(f'AccountNotFoundError: {ae}\n')
                except WithdrawAmountError as we:
                    print(f'WithdrawAmountError: {we}\n')
            else:
                print('Continue with your transaction.')
                
        elif choice == 4:
            yes_no = input('Do you want to see user detail (yes / no)? ').capitalize()
            
            if yes_no == 'Yes':
                print('User Detail')
                acc_number = input('Enter your account number: ')

                try:
                    find_acc = findAccountByAccountNumber(acc_number)

                    if find_acc:
                        find_acc.user_details()
                        
                except AccountNotFoundError as ae:
                    print(f'AccountNotFoundError: {ae}\n')
            else:
                print('Continue with your transaction.')
                
        elif choice == 5:
            print('Thank You for Choosing Us.')
            break
        else:
            print('Invalid transaction choice.')