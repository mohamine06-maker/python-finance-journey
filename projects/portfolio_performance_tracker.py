import numpy as np
import pandas as pd


def load_sample_portfolio() -> pd.DataFrame:
    """Create a sample 10-asset portfolio dataset."""
    portfolio_data = {
        "Ticker": [
            "AAPL", "MSFT", "NVDA", "AMZN", "JPM",
            "XOM", "TSLA", "META", "V", "KO",
        ],
        "Sector": [
            "Technology", "Technology", "Technology", "Consumer Discretionary",
            "Financials", "Energy", "Consumer Discretionary", "Technology",
            "Financials", "Consumer Staples",
        ],
        "Buy_Price": [
            180.0, 400.0, 110.0, 175.0, 195.0,
            115.0, 250.0, 470.0, 270.0, 60.0,
        ],
        "Current_Price": [
            204.0, 432.0, 138.0, 196.0, 188.0,
            122.0, 220.0, 525.0, 285.0, 58.0,
        ],
        "Quantity": [15, 10, 25, 12, 20, 30, 10, 8, 12, 50],
    }
    return pd.DataFrame(portfolio_data)


def evaluate_portfolio(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate invested value, current value, P&L, return %, and status per asset."""
    result = df.copy()
    result["Invested_Value"] = result["Buy_Price"] * result["Quantity"]
    result["Current_Value"] = result["Current_Price"] * result["Quantity"]
    result["Profit_Loss"] = result["Current_Value"] - result["Invested_Value"]
    result["Return_Pct"] = (result["Profit_Loss"] / result["Invested_Value"]) * 100
    result["Status"] = np.where(result["Profit_Loss"] >= 0, "Profit", "Loss")
    return result


def main() -> None:
    pf = evaluate_portfolio(load_sample_portfolio())

    total_invested = pf["Invested_Value"].sum()
    total_current = pf["Current_Value"].sum()
    total_pnl = pf["Profit_Loss"].sum()
    total_return_pct = (total_pnl / total_invested) * 100 if total_invested else 0.0

    best_asset = pf.loc[pf["Profit_Loss"].idxmax()]
    worst_asset = pf.loc[pf["Profit_Loss"].idxmin()]

    print("=== Portfolio Summary ===")
    print(f"Total Invested: {total_invested:.2f}")
    print(f"Current Value:  {total_current:.2f}")
    print(f"Net P&L:        {total_pnl:.2f} ({total_return_pct:.2f}%)")
    print(f"Best Asset:     {best_asset['Ticker']} ({best_asset['Profit_Loss']:.2f})")
    print(f"Worst Asset:    {worst_asset['Ticker']} ({worst_asset['Profit_Loss']:.2f})")

    print("\n=== Ranked by Return % ===")
    print(pf.sort_values(by="Return_Pct", ascending=False)[["Ticker", "Sector", "Return_Pct", "Profit_Loss"]])

    print("\n=== Return > 10% ===")
    print(pf[pf["Return_Pct"] > 10][["Ticker", "Sector", "Return_Pct", "Profit_Loss"]])


if __name__ == "__main__":
    main()
