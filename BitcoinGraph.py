import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

btc = pd.read_csv('BTC.csv')

btc['date'] = pd.to_datetime(btc['date'])
btc.sort_values('date', inplace=True)

plt.figure(figsize=(16,6))
plt.plot(btc['date'], btc['close'], color='orange', label='BTC')

plt.xlabel('Year')
plt.ylabel('Price (USD)')
plt.title('Bitcoin Price History (BTC)')

formatter = FuncFormatter(lambda y, _: f'${y:,.0f}')
plt.gca().yaxis.set_major_formatter(formatter)

max_price = int(btc['close'].max() // 10000 * 10000 + 10000)
yticks = list(range(10000, max_price + 1, 10000))
plt.yticks(yticks)

years = pd.to_datetime(btc['date']).dt.year.unique()
plt.xticks(pd.to_datetime([f'{year}-01-01' for year in years]), labels=years, rotation=45)

plt.legend()
plt.tight_layout()
plt.show()

print("\nBTC Summary Statistics:")
print(btc['close'].describe())
