from ErrorHandling import DepositAmountError, WithdrawAmountError

import random
class Bank:
    def __init__(self, name, balance, address):
        self.__name = name
        self.__balance = balance
        self.__address = address
        self._account_number = self.__name[1:3]+"".join(str(random.randint(0, 9)) for i in range(16))+'NB'

    # Deposit Amount Function
    def depositAmount(self, amount):
        if amount >= 100:
            self.__balance += amount
            print(f'Rs.{amount} has been deposited to A/C no. {self._account_number}.')
        else:
            raise DepositAmountError('Deposit amount must be more than Rs.100.')

    # Withdraw Amount Function
    def withdrawAmount(self, amount):
        if amount < self.__balance:
            self.__balance -= amount
            print(f'Rs.{amount} has been withdrawn from A/C no. {self._account_number}.')
        else:
            raise WithdrawAmountError('Withdraw amount must be less than available balance.')

    def user_details(self):
        print(f'Account Holder Name: {self.__name}')
        print(f'User Address: {self.__address}')
        print(f'Account Number: {self._account_number}')
        print(f'Remaining Balance: Rs.{self.__balance}')