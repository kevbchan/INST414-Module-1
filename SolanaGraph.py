import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

sol = pd.read_csv('SOL.csv')

sol['date'] = pd.to_datetime(sol['date'])
sol.sort_values('date', inplace=True)

plt.figure(figsize=(16,6))
plt.plot(sol['date'], sol['close'], color='purple', label='SOL')

plt.xlabel('Year')
plt.ylabel('Price (USD)')
plt.title('Solana Price History (SOL)')

formatter = FuncFormatter(lambda y, _: f'${y:,.0f}')
plt.gca().yaxis.set_major_formatter(formatter)

max_price = int(sol['close'].max() // 10 * 10 + 10) 
yticks = list(range(0, max_price + 1, 10))
plt.yticks(yticks)

years = pd.to_datetime(sol['date']).dt.year.unique()
plt.xticks(pd.to_datetime([f'{year}-01-01' for year in years]), labels=years, rotation=45)

plt.legend()
plt.tight_layout()
plt.show()

print("\nSOL Summary Statistics:")
print(sol['close'].describe())
