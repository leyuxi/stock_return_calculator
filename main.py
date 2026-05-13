import os
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt


def download_stock_data(ticker, start_date, end_date):
    """
    Download historical stock data from Yahoo Finance.
    """
    stock = yf.Ticker(ticker)
    data = stock.history(start=start_date, end=end_date)

    if data.empty:
        raise ValueError("No data found. Please check the ticker or date range.")

    return data


def calculate_returns(data):
    """
    Calculate daily return and cumulative return.
    """
    data = data.copy()

    data["Daily Return"] = data["Close"].pct_change()
    data["Cumulative Return"] = data["Close"] / data["Close"].iloc[0] - 1

    return data


def show_summary(data, ticker):
    """
    Print key return statistics.
    """
    latest_close = data["Close"].iloc[-1]
    total_return = data["Cumulative Return"].iloc[-1]
    average_daily_return = data["Daily Return"].mean()

    best_day = data["Daily Return"].idxmax()
    worst_day = data["Daily Return"].idxmin()
    best_return = data["Daily Return"].max()
    worst_return = data["Daily Return"].min()

    print("\n========== Stock Return Summary ==========")
    print(f"Ticker: {ticker}")
    print(f"Latest Close Price: {latest_close:.2f}")
    print(f"Total Return: {total_return:.2%}")
    print(f"Average Daily Return: {average_daily_return:.2%}")
    print(f"Best Day: {best_day.date()} / Return: {best_return:.2%}")
    print(f"Worst Day: {worst_day.date()} / Return: {worst_return:.2%}")
    print("==========================================\n")


def save_to_csv(data, ticker):
    """
    Save the result to a CSV file.
    """
    os.makedirs("output", exist_ok=True)

    output_path = f"output/{ticker}_returns.csv"
    data.to_csv(output_path)

    print(f"CSV result saved to: {output_path}")


def plot_stock_data(data, ticker):
    """
    Plot close price and cumulative return.
    """
    os.makedirs("output", exist_ok=True)

    plt.figure(figsize=(10, 5))
    plt.plot(data.index, data["Close"])
    plt.title(f"{ticker} Close Price")
    plt.xlabel("Date")
    plt.ylabel("Close Price")
    plt.grid(True)
    plt.savefig(f"output/{ticker}_close_price.png")
    plt.show()

    plt.figure(figsize=(10, 5))
    plt.plot(data.index, data["Cumulative Return"])
    plt.title(f"{ticker} Cumulative Return")
    plt.xlabel("Date")
    plt.ylabel("Cumulative Return")
    plt.grid(True)
    plt.savefig(f"output/{ticker}_cumulative_return.png")
    plt.show()

    print(f"Charts saved to output folder.")


def main():
    """
    Main program.
    """
    print("Welcome to Stock Return Calculator")

    # 简单输入检查：不能为空，否则提示并让用户重新输入
    while True:
        ticker = input("Enter stock ticker, for example AAPL, MSFT, TSLA, 0700.HK: ").strip().upper()
        if ticker:
            break
        print("Ticker cannot be empty. Please try again.")

    while True:
        start_date = input("Enter start date, for example 2023-01-01: ").strip()
        if start_date:
            break
        print("Start date cannot be empty. Please try again.")

    while True:
        end_date = input("Enter end date, for example 2024-01-01: ").strip()
        if end_date:
            break
        print("End date cannot be empty. Please try again.")

    try:
        data = download_stock_data(ticker, start_date, end_date)
        data = calculate_returns(data)

        show_summary(data, ticker)
        save_to_csv(data, ticker)
        plot_stock_data(data, ticker)

        print("\nLast 5 rows:")
        print(data[["Close", "Daily Return", "Cumulative Return"]].tail())

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()