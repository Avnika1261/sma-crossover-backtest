import pandas as pd
import numpy as np

# Load real historical Apple stock data (2015-2017, from plotly/datasets public repo)
data = pd.read_csv('apple.csv', parse_dates=['Date'])
data = data.sort_values('Date').reset_index(drop=True)
data = data.rename(columns={'AAPL.Close': 'Close'})

# Strategy: Moving Average Crossover (SMA 20 vs SMA 50)
data['SMA_20'] = data['Close'].rolling(window=20).mean()
data['SMA_50'] = data['Close'].rolling(window=50).mean()

# Signal: 1 = long (SMA20 > SMA50), 0 = flat
data['Signal'] = 0
data.loc[data['SMA_20'] > data['SMA_50'], 'Signal'] = 1

# Daily returns
data['Returns'] = data['Close'].pct_change()

# Strategy returns: use yesterday's signal (no lookahead bias) applied to today's return
data['Strategy_Returns'] = data['Returns'] * data['Signal'].shift(1)

# Drop initial NaN rows (from rolling windows)
data = data.dropna(subset=['Strategy_Returns', 'Returns']).reset_index(drop=True)

# Cumulative returns
data['Cumulative_Strategy'] = (1 + data['Strategy_Returns']).cumprod()
data['Cumulative_BuyHold'] = (1 + data['Returns']).cumprod()

# Performance metrics
total_days = len(data)
strategy_total_return = (data['Cumulative_Strategy'].iloc[-1] - 1) * 100
buyhold_total_return = (data['Cumulative_BuyHold'].iloc[-1] - 1) * 100

# Annualized Sharpe Ratio (assuming 252 trading days/year, risk-free rate ~0 for simplicity)
strategy_sharpe = (data['Strategy_Returns'].mean() / data['Strategy_Returns'].std()) * np.sqrt(252)
buyhold_sharpe = (data['Returns'].mean() / data['Returns'].std()) * np.sqrt(252)

# Max drawdown
def max_drawdown(cum_returns):
    rolling_max = cum_returns.cummax()
    drawdown = (cum_returns - rolling_max) / rolling_max
    return drawdown.min() * 100

strategy_mdd = max_drawdown(data['Cumulative_Strategy'])
buyhold_mdd = max_drawdown(data['Cumulative_BuyHold'])

# Number of trades (signal changes)
data['Trade'] = data['Signal'].diff().abs()
num_trades = data['Trade'].sum()

print(f"Dataset: AAPL daily prices, {data['Date'].iloc[0].date()} to {data['Date'].iloc[-1].date()} ({total_days} trading days)")
print(f"\n--- Strategy: SMA 20/50 Crossover ---")
print(f"Total Return: {strategy_total_return:.2f}%")
print(f"Sharpe Ratio (annualized): {strategy_sharpe:.3f}")
print(f"Max Drawdown: {strategy_mdd:.2f}%")
print(f"Number of trades: {int(num_trades)}")
print(f"\n--- Benchmark: Buy & Hold ---")
print(f"Total Return: {buyhold_total_return:.2f}%")
print(f"Sharpe Ratio (annualized): {buyhold_sharpe:.3f}")
print(f"Max Drawdown: {buyhold_mdd:.2f}%")

data.to_csv('backtest_results.csv', index=False)
