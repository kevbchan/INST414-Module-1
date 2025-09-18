import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator

eth = pd.read_csv('ETH.csv')

eth['date'] = pd.to_datetime(eth['date'])
eth.sort_values('date', inplace=True)


plt.figure(figsize=(16,6))
plt.plot(eth['date'], eth['close'], color='blue', label='ETH')

plt.xlabel('Year')
plt.ylabel('Price (USD)')
plt.title('Ethereum Price History (ETH)')

plt.gca().yaxis.set_major_locator(MaxNLocator(nbins=10))
plt.gca().yaxis.set_major_formatter(FuncFormatter(lambda y, _: f'${y:,.0f}'))


years = eth['date'].dt.year.unique()
plt.xticks(pd.to_datetime([f'{year}-01-01' for year in years]), labels=years, rotation=45)

plt.legend()
plt.tight_layout()
plt.show()

print("\nETH Summary Statistics:")
print(eth['close'].describe())
