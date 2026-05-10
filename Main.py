import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("Penguins_Data.csv")
print(df.isnull().any())
subset = df.iloc[:100]
plt.figure(figsize=(12, 8))
sns.heatmap(subset.isnull() , cbar=False , cmap=("viridis"))
plt.show()
df = df.dropna(how="all")
