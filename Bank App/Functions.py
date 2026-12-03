from Storage import all_accounts
from Bank import Bank
from ErrorHandling import DepositAmountError, AccountNotFoundError

def findAccountByAccountNumber(acc_number):
    for account in all_accounts:
        if acc_number == account._account_number:
            return account
    else:
        raise AccountNotFoundError('Account with given account does not exists in database.')
    

def createAccount():
    name = input('Enter name for your account: ')
    initial_balance = int(input('Enter your initial deposit balance: '))
    
    if initial_balance >= 100:
        address = input('Enter your permanent address: ')
        b = Bank(name, initial_balance, address)
        all_accounts.append(b)

        print(f'Account created with name {name} and account number {b._account_number}.')
        print(f'Rs.{initial_balance} has been deposited to A/C no. {b._account_number}.')
        print('\n')
    else:
        raise DepositAmountError('Deposit amount must be more than Rs.100.')