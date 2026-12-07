# SMA Crossover Strategy Backtest (AAPL)

## Overview
A systematic trading strategy backtest using a classic Simple Moving Average (SMA) crossover
rule, tested on real historical AAPL daily price data (Feb 2015 – Feb 2017, 505 trading days),
and compared against a passive Buy & Hold benchmark on the same stock and period.

## Strategy Logic
- Go long (hold the stock) when the 20-day SMA is above the 50-day SMA.
- Go flat (hold cash) when the 20-day SMA is below the 50-day SMA.
- No leverage, no shorting — a simple trend-following rule.
- Signals are applied with a 1-day lag to avoid lookahead bias (using today's signal to trade
  tomorrow's return, not today's).

## Dataset
Daily OHLC price data for AAPL, sourced from a public historical dataset
(plotly/datasets, `finance-charts-apple.csv`), covering 2015-02-18 to 2017-02-16.

## Results

| Metric | SMA Crossover Strategy | Buy & Hold |
|---|---|---|
| Total Return | 6.43% | 5.88% |
| Annualized Sharpe Ratio | 0.281 | 0.239 |
| Max Drawdown | -21.87% | -32.08% |
| Number of Trades | 11 | 1 (single buy) |

## Key Finding
Over this specific period, the SMA crossover strategy slightly outperformed Buy & Hold on
both total return and risk-adjusted return (Sharpe ratio), and meaningfully reduced the
maximum drawdown (-21.87% vs -32.08%) by sitting out of the market during the mid-2015 to
early-2016 downtrend. This is a reasonably realistic outcome for a simple trend-following
strategy: it doesn't dramatically beat the market, but it does reduce downside risk during
a sustained decline, at the cost of some upside during the fastest recovery periods.

## Honest Limitations
- This backtest ignores transaction costs and slippage, which would reduce the strategy's
  real-world return given its 11 trades.
- A single stock over a 2-year window is a small sample; results would need to be tested
  across multiple assets and time periods to draw a reliable conclusion.
- This is a well-known, simple strategy used here to demonstrate backtesting methodology,
  not a proprietary or optimized trading model.

## Tech Stack
Python, Pandas, NumPy, Matplotlib

## Files
- `backtest.py` — strategy logic, signal generation, and performance metrics
- `plot.py` — generates the comparison chart
- `apple.csv` — source price data
- `backtest_results.csv` — full daily output with signals and returns
- `backtest_chart.png` — cumulative return comparison chart
