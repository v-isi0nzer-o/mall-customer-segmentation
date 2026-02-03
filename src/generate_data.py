import pandas as pd
import numpy as np
import os

np.random.seed(42)


def generate_mall_data(n_samples=200):
    customer_ids = [f"CUST-{i:04d}" for i in range(1, n_samples + 1)]
    data = []

    # Group 1: Sensible / Budget (Low Income, Low Spending)
    # Income 180k-400k THB (15k-33k/month), Low Spending Score (5-30)
    for _ in range(40):
        data.append(
            [
                np.random.randint(18, 50),  # Age
                np.random.randint(180, 400),  # Annual Income
                np.random.randint(5, 30),  # Spending Score
            ]
        )

    # Group 2: 'Standard' (Moderate Income, Moderate Spending)
    # Income 450k-850k THB (37k-70k/month), Moderate Spending Score (40-60)
    for _ in range(80):
        data.append(
            [
                np.random.randint(22, 60),
                np.random.randint(450, 850),
                np.random.randint(40, 60),
            ]
        )

    # Group 3: Target / Big Spenders (High Income, High Spending)
    # Income 900k-2.5M THB (75k-200k+/month), High Spending Score (70-95)
    for _ in range(35):
        data.append(
            [
                np.random.randint(25, 45),
                np.random.randint(900, 2500),
                np.random.randint(70, 95),
            ]
        )

    # Group 4: Savers (High Income, Low Spending)
    # Income 900k-2.5M THB, Low Spending Score (5-30)
    for _ in range(30):
        data.append(
            [
                np.random.randint(35, 60),
                np.random.randint(900, 2500),
                np.random.randint(5, 30),
            ]
        )

    # Group 5: Impulsive (Low Income, High Spending)
    # Income 180k-400k THB, High Spending Score (60-90)
    for _ in range(15):
        data.append(
            [
                np.random.randint(18, 28),
                np.random.randint(180, 400),
                np.random.randint(60, 90),
            ]
        )

    df = pd.DataFrame(data, columns=["Age", "Annual_Income_kTHB", "Spending_Score"])
    df["CustomerID"] = customer_ids

    # Shuffle
    df = df.sample(frac=1).reset_index(drop=True)
    df = df[["CustomerID", "Age", "Annual_Income_kTHB", "Spending_Score"]]
    return df


if not os.path.exists("data"):
    os.makedirs("data")

df = generate_mall_data(200)
df.to_csv("data/mall_customers.csv", index=False)
