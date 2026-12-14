# Question: SavingsAccount

class SavingsAccount:

    # Constructor
    def __init__(self, account_id: int, balance: float,
                 previous_balance: float,
                 annual_interest_rate: float) -> None:
        self.account_id = account_id
        self.balance = balance
        self.previous_balance = previous_balance
        self.annual_interest_rate = annual_interest_rate

    # Change the annual interest rate
    def set_interest_rate(self, rate: float) -> None:
        self.annual_interest_rate = rate

    # Calculate the monthly interest rate
    def get_monthly_interest_rate(self) -> float:
        return self.annual_interest_rate / 12 / 100

    # Calculate the monthly interest amount
    def get_monthly_interest(self) -> float:
        return self.balance * self.get_monthly_interest_rate()

    # Calculate the percentage change in balance
    def get_balance_change_percent(self) -> float:
        percentage = ((self.balance - self.previous_balance) /
                      self.previous_balance) * 100
        return percentage

    # Withdraw money from the account
    def withdraw(self, amount: float) -> None:
        if amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance = self.balance - amount

    # Deposit money into the account
    def deposit(self, amount: float) -> None:
        self.balance = self.balance + amount


# Main function
def main() -> None:

    # Create a SavingsAccount object
    account = SavingsAccount(1122, 20000.0, 18500.0, 4.5)

    # Withdraw $2,500
    account.withdraw(2500.0)

    # Deposit $3,000
    account.deposit(3000.0)

    # Display account information
    print("Account ID:", account.account_id)
    print("Current Balance: $" + format(account.balance, ".2f"))
    print("Monthly Interest Rate:",
          format(account.get_monthly_interest_rate(), ".5f"))
    print("Monthly Interest: $",
          format(account.get_monthly_interest(), ".2f"), sep="")
    print("Balance Change Percentage:",
          format(account.get_balance_change_percent(), ".2f") + "%")


if __name__ == "__main__":
    main()
