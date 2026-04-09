import pandas as pd
import matplotlib.pyplot as plt

data = {
    'State': ['Telangana', 'Telangana', 'Telangana',
              'Maharashtra', 'Maharashtra', 'Maharashtra',
              'Tamil Nadu', 'Tamil Nadu', 'Tamil Nadu'],
    
    'Year': [2018, 2020, 2024,
             2018, 2020, 2024,
             2018, 2020, 2024],
    
    'Accidents': [21000, 19500, 24000,
                  35000, 32000, 38000,
                  45000, 42000, 50000]
}

df = pd.DataFrame(data)

print("\nDataset:\n")
print(df)

latest_year = df['Year'].max()

top_states = df[df['Year'] == latest_year].sort_values(by='Accidents', ascending=False)

print(f"\nTop States in {latest_year}:\n")
print(top_states[['State', 'Accidents']])

df['GrowthRate'] = df.groupby('State')['Accidents'].pct_change() * 100

print("\nGrowth Rate:\n")
print(df)

print("\nSummary:\n")
print(df.describe())

print("\nInsights:\n")
print("1. Accident cases show an increasing trend over years.")
print("2. Tamil Nadu and Maharashtra have highest accident counts.")
print("3. Growth rate varies across states.")
print("4. Temporary drop observed in 2020 due to lockdown.")

plt.figure()

for state in df['State'].unique():
    subset = df[df['State'] == state]
    plt.plot(subset['Year'], subset['Accidents'], marker='o', label=state)

plt.title("State-wise Accident Growth")
plt.xlabel("Year")
plt.ylabel("Number of Accidents")
plt.legend()
plt.grid()

plt.show()
