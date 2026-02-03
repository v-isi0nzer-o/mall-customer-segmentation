# Mall Customer Segmentation: Thai Market Analytics

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Library-Scikit--Learn-orange?logo=scikit-learn&logoColor=white)
![Status](https://img.shields.io/badge/Status-Completed-success)

## Summary
This project leverages **Unsupervised Machine Learning (K-Means Clustering)** to segment mall customers based on their **Annual Income (THB)** and **Spending Behavior**.

The model successfully identifies **5 distinct customer personas**, enabling the marketing team to launch targeted campaigns, optimize budget allocation, and improve customer retention rates.

---

## Customer Persona Analysis
Using **K-Means Clustering**, we identified 5 strategic segments. Below is the business profile and recommended strategy for each:

| Cluster | Persona Name | Income Profile (THB/Year) | Spending Score | Recommended Strategy |
| :--- | :--- | :--- | :--- | :--- |
| **VIP** | **High Net Worth** | ~1.5M - 2.5M | High (60-100) | **Exclusive Access:** Offer Infinite credit cards, concierge services, and luxury brand cross-selling. |
| **Savers** | **Wealthy Savers** | ~1.5M - 2.5M | Low (5-40) | **Investment Focus:** Pitch RMF/SSF funds, high-yield insurance, and "Value for Money" premium goods. |
| **Standard** | **Middle Class** | ~500k - 900k | Moderate (40-60) | **Retention:** Focus on standard credit card promotions, point accumulation, and 0% installment plans. |
| **Impulsive**| **Youth / First Jobbers**| ~200k - 400k | High (60-90) | **Trend & Speed:** Target with fashion trends, "Must-Have" gadgets, and seasonal flash sales. |
| **Budget** | **Value Hunters** | ~200k - 400k | Low (5-40) | **Price Sensitive:** Attract with discount coupons, "Buy 1 Get 1 Free", and clearance sales. |

> *Note: Income figures are based on the synthetic dataset generated to simulate Thai salary ranges.*

---

## Visualizations

### 1. Market Segmentation Map
*Visualizing the 5 customer groups based on Annual Income (X-axis) vs. Spending Score (Y-axis).*
![Customer Segments](images/customer_segments_thai.png)
> **Observation:** The clusters are clearly separated, validating the effectiveness of the K-Means algorithm. The **Red X** marks the centroid (representative) of each group.

### 2. Optimal Cluster Selection (Elbow Method)
*Using mathematical optimization to determine that K=5 is the best number of segments.*
![Elbow Method](images/elbow_method.png)

---

## Tech Stack & Methodology
* **Language:** Python
* **Data Processing:** Pandas, NumPy
* **Machine Learning:** Scikit-learn (K-Means Clustering)
* **Visualization:** Seaborn, Matplotlib

---

## Project Structure
```text
mall-customer-segmentation/
├── data/
│   ├── mall_customers.csv                 # Raw synthetic dataset
│   └── mall_customers_with_clusters.csv   # Processed data with Cluster IDs
├── images/                                # Generated visualization graphs
│   ├── customer_segments_thai.png
│   ├── distribution_plot.png
│   └── elbow_method.png
├── models/
│   └── kmeans_model.pkl                   # Saved model for future inference
├── notebooks/
│   └── clustering.ipynb                   # Main analysis notebook
├── src/
│   ├── generate_data.py                   # Script to generate Thai-context data
│   └── requirements.txt                   # Project dependencies
└── README.md                              # Project Documentation