import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("cleaned_data.csv")

print(df.describe())

df['department'].value_counts().plot(kind='bar')
plt.show()