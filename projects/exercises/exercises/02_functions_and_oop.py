def calculate_return(entry_price: float, exit_price: float) -> float:
    """Calculate percentage return between entry and exit prices."""
    if entry_price == 0:
        raise ValueError("Entry price cannot be zero.")
    return ((exit_price - entry_price) / entry_price) * 100


def calculate_profit(entry_price: float, exit_price: float, quantity: float) -> float:
    """Calculate total monetary profit or loss for a position."""
    return (exit_price - entry_price) * quantity


def calculate_average(values: list[float]) -> float:
    """Return the arithmetic mean of a non-empty list of numbers."""
    if not values:
        raise ValueError("Values list cannot be empty.")
    return sum(values) / len(values)


def find_min_max(values: list[float]) -> tuple[float, float]:
    """Return the minimum and maximum values from a non-empty list."""
    if not values:
        raise ValueError("Values list cannot be empty.")
    return min(values), max(values)


class Dog:
    """Simple class representing a dog and its basic actions."""

    def __init__(self, name: str, breed: str, age: int) -> None:
        self.name = name
        self.breed = breed
        self.age = age

    def bark(self) -> str:
        return f"{self.name} says: Woof!"

    def describe(self) -> str:
        return f"{self.name} ({self.breed}, {self.age} years old)"


class BankAccount:
    """Simple bank account class supporting deposits, withdrawals, and balance checks."""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner
        self.balance = float(balance)

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        return self.balance

    def get_balance(self) -> float:
        return self.balance


def main() -> None:
    print("--- Functions Demo ---")
    print(f"Return %: {calculate_return(150.0, 168.0):.2f}%")
    print(f"Profit:   {calculate_profit(150.0, 168.0, 20):.2f}")

    sample_returns = [2.5, -1.2, 4.8, 1.1, -0.5]
    low, high = find_min_max(sample_returns)
    print(f"Average return: {calculate_average(sample_returns):.2f}%")
    print(f"Min / Max:      {low:.2f}% / {high:.2f}%")

    print("\n--- OOP Demo ---")
    dog = Dog(name="Rex", breed="German Shepherd", age=3)
    print(dog.describe())
    print(dog.bark())

    account = BankAccount(owner="Amine", balance=1000.0)
    account.deposit(250.0)
    account.withdraw(150.0)
    print(f"Account balance for {account.owner}: {account.get_balance():.2f}")


if __name__ == "__main__":
    main()
