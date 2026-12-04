import random


def loops_and_conditionals_demo() -> None:
    """Demonstrate basic loops, conditionals, and string formatting."""
    print("--- Loops & Conditionals ---")
    for i in range(1, 6):
        status = "even" if i % 2 == 0 else "odd"
        print(f"Number {i} is {status}")

    score = 85
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    else:
        grade = "Needs Improvement"
    print(f"Sample score {score} -> Grade: {grade}")


def collections_demo() -> None:
    """Demonstrate lists and dictionaries with financial examples."""
    print("\n--- Lists & Dictionaries ---")
    watchlist = ["AAPL", "MSFT", "NVDA", "TSLA"]
    watchlist.append("GOOGL")
    print("Watchlist:", watchlist, "| Count:", len(watchlist))

    prices = {
        "AAPL": 195.0,
        "MSFT": 425.0,
        "NVDA": 135.0,
    }
    for ticker, price in prices.items():
        print(f"{ticker}: ${price:.2f}")


def calculator(a: float, b: float, operation: str) -> float | str:
    """Perform basic arithmetic for two numbers."""
    if operation == "+":
        return a + b
    if operation == "-":
        return a - b
    if operation == "*":
        return a * b
    if operation == "/":
        return a / b if b != 0 else "Error: Division by zero"
    return "Error: Unsupported operation"


def roll_dice(sides: int = 6) -> int:
    """Roll a die with the specified number of sides."""
    return random.randint(1, sides)


def play_rock_paper_scissors(user_choice: str) -> str:
    """Play a single round of Rock-Paper-Scissors against the computer."""
    choices = ["rock", "paper", "scissors"]
    user = user_choice.strip().lower()
    if user not in choices:
        return "Invalid choice. Choose rock, paper, or scissors."

    computer = random.choice(choices)
    if user == computer:
        return f"Draw! Both chose {user}."

    wins = {
        ("rock", "scissors"),
        ("paper", "rock"),
        ("scissors", "paper"),
    }
    if (user, computer) in wins:
        return f"You win! {user} beats {computer}."
    return f"Computer wins! {computer} beats {user}."


def convert_currency(amount: float, rate: float, from_curr: str = "USD", to_curr: str = "EUR") -> float:
    """Convert an amount from one currency to another using a given exchange rate."""
    return amount * rate


def evaluate_return_and_profit(entry_price: float, exit_price: float, quantity: float) -> dict:
    """Calculate profit/loss and percentage return for a position."""
    profit = (exit_price - entry_price) * quantity
    return_pct = ((exit_price - entry_price) / entry_price) * 100 if entry_price else 0.0
    outcome = "Profit" if profit > 0 else ("Loss" if profit < 0 else "Break-even")
    return {
        "profit": round(profit, 2),
        "return_pct": round(return_pct, 2),
        "outcome": outcome,
    }


def main() -> None:
    loops_and_conditionals_demo()
    collections_demo()

    print("\n--- Mini Scripts Examples ---")
    print("10 + 5 =", calculator(10, 5, "+"))
    print("Dice roll:", roll_dice())
    print("RPS round:", play_rock_paper_scissors("rock"))
    print("Currency conversion (100 USD @ 0.92):", f"{convert_currency(100, 0.92):.2f} EUR")
    print("Trade check:", evaluate_return_and_profit(100.0, 112.5, 10))


if __name__ == "__main__":
    main()
