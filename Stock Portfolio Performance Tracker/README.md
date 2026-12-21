# Stock Portfolio Performance Tracker

A Python program that records the stocks you own and calculates how much you've gained or lost on each one, using live prices from yfinance.

## What it does

For each stock you enter, the program:

- Looks up the current price using yfinance
- Works out the amount you invested (buy price × shares)
- Works out the current value (current price × shares)
- Calculates the gain or loss, and the percentage change
- Saves the result to `portfolio_summary.csv`

It uses `constituents.csv`, the list of S&P 500 companies, to find each company's name from its ticker.

## How to run

1. Keep `portfolio.py` and `constituents.csv` in the same folder.
2. Run the program with `python portfolio.py`.
3. Type a ticker, such as `AAPL`, and press Enter.
4. Type the buying price and the number of shares.
5. Repeat for each stock.
6. Type `DONE` when you've finished. The results are saved to `portfolio_summary.csv`.

Type `DONE` to finish, rather than stopping the program with Ctrl+C. The results are only written to the file when the program closes normally.

## Example

For 5 shares of AAPL bought at 300 and currently priced at 338.65:

- Amount invested: 1500
- Current value: 1693.25
- Gain: 193.25 (12.88%)

Invalid tickers are skipped, and the program prints "Invalid input." for them.

## Tools used

- Python 3
- yfinance
- csv

## What I learned

- Fetching live stock prices with yfinance
- Reading a CSV file with `csv.DictReader` and writing one with `csv.writer`
- Handling invalid input with `continue`
- Using `open()` with `"w"` and `newline=""` to write a CSV file correctly
- Why data is only saved when the file closes, so the program should end with `DONE` rather than Ctrl+C
