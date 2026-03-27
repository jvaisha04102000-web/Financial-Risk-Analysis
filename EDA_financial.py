import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("financial_dataset.csv")

print(df.head())
print(df.describe())

df["risk"].value_counts().plot(kind="bar")
plt.title("Risk Distribution")
plt.show()

df.groupby("risk")["income"].mean().plot(kind="bar")
plt.title("Income vs Risk")
plt.show()

df.groupby("risk")["credit_score"].mean().plot(kind="bar")
plt.title("credit score vs Risk")
plt.show()

