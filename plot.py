import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv('backtest_results.csv', parse_dates=['Date'])

fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(data['Date'], data['Cumulative_Strategy'], label='SMA Crossover Strategy', linewidth=2)
ax.plot(data['Date'], data['Cumulative_BuyHold'], label='Buy & Hold (AAPL)', linewidth=2, linestyle='--')
ax.set_title('Backtest: SMA 20/50 Crossover Strategy vs Buy & Hold (AAPL, 2015-2017)')
ax.set_xlabel('Date')
ax.set_ylabel('Cumulative Return (1 = starting value)')
ax.legend()
ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig('backtest_chart.png', dpi=120)
print("Chart saved")
