import pandas as pd
import numpy as np

np.random.seed(42)

data = pd.DataFrame({
    "age" : np.random.randint(21, 60, 1000),
    "income" : np.random.randint(20000, 100000, 1000),
    "loan_amount": np.random.randint(5000, 50000, 1000),
    "credit_score" : np.random.randint(300, 850, 1000),
    "employment_years" : np.random.randint(0, 20, 1000),
    "existing_loans" : np.random.randint(0, 5, 1000)
})

data["risk"] = np.where(
    (data["credit_score"] < 500) |
    (data["income"] < 30000) |
    (data["existing_loans"] > 2),
    1, 0
)

data.to_csv("financial_dataset.csv", index=False)

print("Dataset created!")