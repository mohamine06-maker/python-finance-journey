from pathlib import Path
import numpy as np
import pandas as pd


def load_sample_trades() -> pd.DataFrame:
    """Create a sample 20-trade dataset for demonstration."""
    data = {
        "Date": pd.date_range(start="2026-01-05", periods=20, freq="3D"),
        "Ticker": [
            "AAPL", "MSFT", "NVDA", "JPM", "XOM",
            "TSLA", "GOOGL", "META", "BAC", "CVX",
            "AAPL", "NVDA", "AMZN", "GS", "SLB",
            "MSFT", "AMD", "JPM", "NFLX", "XOM",
        ],
        "Sector": [
            "Technology", "Technology", "Technology", "Financials", "Energy",
            "Consumer Discretionary", "Technology", "Technology", "Financials", "Energy",
            "Technology", "Technology", "Consumer Discretionary", "Financials", "Energy",
            "Technology", "Technology", "Financials", "Communication", "Energy",
        ],
        "Entry": [
            185.0, 410.0, 120.0, 190.0, 112.0,
            240.0, 170.0, 480.0, 36.0, 155.0,
            192.0, 135.0, 178.0, 450.0, 48.0,
            425.0, 165.0, 202.0, 610.0, 118.0,
        ],
        "Exit": [
            198.0, 428.0, 132.0, 184.0, 119.0,
            222.0, 176.0, 452.0, 38.5, 149.0,
            186.0, 146.0, 190.0, 468.0, 45.0,
            415.0, 177.0, 212.0, 595.0, 124.0,
        ],
        "Quantity": [
            20, 10, 35, 25, 40,
            15, 30, 8, 100, 20,
            25, 30, 20, 10, 60,
            12, 25, 20, 6, 35,
        ],
    }
    return pd.DataFrame(data)


def enrich_trades(df: pd.DataFrame) -> pd.DataFrame:
    """Compute position value, profit/loss, percentage return, and trade outcome."""
    result = df.copy()
    result["Position_Value"] = result["Entry"] * result["Quantity"]
    result["Profit"] = (result["Exit"] - result["Entry"]) * result["Quantity"]
    result["Return_Pct"] = ((result["Exit"] - result["Entry"]) / result["Entry"]) * 100
    result["Status"] = np.where(result["Profit"] >= 0, "Win", "Loss")
    return result


def summarize_performance(df: pd.DataFrame) -> dict:
    """Calculate key trading metrics by trade, ticker, and sector."""
    total_trades = len(df)
    winning_trades = int((df["Profit"] > 0).sum())
    losing_trades = int((df["Profit"] < 0).sum())

    ticker_perf = df.groupby("Ticker")["Profit"].sum()
    sector_perf = df.groupby("Sector")["Profit"].sum()

    return {
        "total_profit": float(df["Profit"].sum()),
        "average_profit": float(df["Profit"].mean()),
        "max_profit": float(df["Profit"].max()),
        "min_profit": float(df["Profit"].min()),
        "winning_trades": winning_trades,
        "losing_trades": losing_trades,
        "win_rate": (winning_trades / total_trades) * 100 if total_trades else 0.0,
        "loss_rate": (losing_trades / total_trades) * 100 if total_trades else 0.0,
        "best_ticker": (ticker_perf.idxmax(), float(ticker_perf.max())),
        "worst_ticker": (ticker_perf.idxmin(), float(ticker_perf.min())),
        "best_sector": (sector_perf.idxmax(), float(sector_perf.max())),
        "worst_sector": (sector_perf.idxmin(), float(sector_perf.min())),
    }


def main(csv_path: Path | None = None) -> None:
    raw_df = pd.read_csv(csv_path) if csv_path and csv_path.exists() else load_sample_trades()
    trades_df = enrich_trades(raw_df)
    metrics = summarize_performance(trades_df)

    print("=== Trade Summary ===")
    print(f"Total Profit: {metrics['total_profit']:.2f}")
    print(f"Average Profit: {metrics['average_profit']:.2f}")
    print(f"Best / Worst Trade Profit: {metrics['max_profit']:.2f} / {metrics['min_profit']:.2f}")
    print(f"Win Rate: {metrics['win_rate']:.2f}% ({metrics['winning_trades']}W / {metrics['losing_trades']}L)")
    print(f"Best Ticker: {metrics['best_ticker'][0]} ({metrics['best_ticker'][1]:.2f})")
    print(f"Worst Ticker: {metrics['worst_ticker'][0]} ({metrics['worst_ticker'][1]:.2f})")
    print(f"Best Sector: {metrics['best_sector'][0]} ({metrics['best_sector'][1]:.2f})")
    print(f"Worst Sector: {metrics['worst_sector'][0]} ({metrics['worst_sector'][1]:.2f})")

    print("\n=== Top 5 Trades by Profit ===")
    print(trades_df.sort_values(by="Profit", ascending=False)[["Date", "Ticker", "Profit", "Return_Pct"]].head(5))


if __name__ == "__main__":
    sample_file = Path(__file__).resolve().parent.parent / "data" / "sample_trades.csv"
    main(sample_file)
