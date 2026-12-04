import pandas as pd


def companies_demo() -> pd.DataFrame:
    """Create and inspect a simple companies DataFrame."""
    df = pd.DataFrame({
        "Company": ["Apple", "Microsoft", "Nvidia", "JPMorgan"],
        "Sector": ["Tech", "Tech", "Tech", "Finance"],
        "Market_Cap_B": [3200, 3100, 2900, 620],
    })
    print("--- Companies DataFrame ---")
    print(df)
    print("Tech companies:\n", df[df["Sector"] == "Tech"][["Company", "Market_Cap_B"]])
    return df


def grades_and_employees_demo() -> None:
    """Demonstrate filtering, column creation, and basic aggregation."""
    grades = pd.DataFrame({
        "Student": ["Amina", "Yacine", "Salma", "Karim"],
        "Score": [16.5, 13.0, 18.0, 11.5],
    })
    grades["Passed"] = grades["Score"] >= 12.0
    print("\n--- Student Grades ---")
    print(grades)

    employees = pd.DataFrame({
        "Name": ["Sara", "Bilal", "Nadia", "Omar"],
        "Department": ["Finance", "Analytics", "Finance", "Analytics"],
        "Salary": [1200, 1450, 1350, 1500],
    })
    print("\n--- Average Salary by Department ---")
    print(employees.groupby("Department")["Salary"].mean())


def products_and_mini_portfolio_demo() -> None:
    """Demonstrate products table and a simple portfolio DataFrame."""
    products = pd.DataFrame({
        "Product": ["Laptop", "Monitor", "Keyboard", "Mouse"],
        "Price": [900, 300, 80, 40],
        "Units_Sold": [12, 25, 40, 60],
    })
    products["Revenue"] = products["Price"] * products["Units_Sold"]
    print("\n--- Products Revenue (Sorted) ---")
    print(products.sort_values(by="Revenue", ascending=False))

    mini_portfolio = pd.DataFrame({
        "Asset": ["AAPL", "MSFT", "XOM"],
        "Shares": [10, 8, 20],
        "Price": [195.0, 425.0, 118.0],
    })
    mini_portfolio["Value"] = mini_portfolio["Shares"] * mini_portfolio["Price"]
    print("\n--- Mini Portfolio ---")
    print(mini_portfolio)
    print(f"Total Mini Portfolio Value: {mini_portfolio['Value'].sum():.2f}")


def main() -> None:
    companies_demo()
    grades_and_employees_demo()
    products_and_mini_portfolio_demo()


if __name__ == "__main__":
    main()
