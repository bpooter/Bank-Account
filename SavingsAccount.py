from BankAccount import BankAccount
import random


class SavingsAccount(BankAccount):


    def __init__(self, customer_name, current_balance, minimum_balance):
        super().__init__(customer_name, current_balance, minimum_balance)

        # private account number variable
        self.__account_number = random.randint(100000000, 999999999)

        # protected routing and transfer limit variables
        self._routing_number = random.randint(10000000, 99999999)
        self._interest_rate = random.uniform(0.0, 1.0)

