from BankAccount import BankAccount

def main():
    account_1 = BankAccount("Ted Lasso", 500, 100)
    account_2 = BankAccount("Spongebob Squarepants", 600, 100)

    # invalid withdrawal due to minimum amount
    account_1.print_customer_information_including_bank_title()
    account_1.withdraw(450)

    # valid withdrawal
    account_1.print_customer_information_including_bank_title()
    account_1.withdraw(300)
    account_1.print_customer_information_including_bank_title()

    # invalid deposit of a negative amount
    account_2.print_customer_information_including_bank_title()
    account_2.deposit(-600)

    # valid deposit
    account_2.print_customer_information_including_bank_title()
    account_2.deposit(300)
    account_2.print_customer_information_including_bank_title()

if __name__ == '__main__':
    main()

