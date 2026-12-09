from pathlib import Path

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

FEATURES = ["Annual Income (k$)", "Spending Score (1-100)"]


def segment_customers(customers: pd.DataFrame) -> pd.DataFrame:
    features = customers[FEATURES]
    scaled_features = StandardScaler().fit_transform(features)

    model = KMeans(
        n_clusters=5,
        init="k-means++",
        random_state=42,
        n_init=10,
    )

    results = customers.copy()
    results["Cluster"] = model.fit_predict(scaled_features)
    return results


if __name__ == "__main__":
    csv_path = Path(__file__).resolve().parents[1] / "data" / "customers.csv"
    customers = pd.read_csv(csv_path)
    results = segment_customers(customers)

    print(f"Total customers: {len(results)}")
    print(results.groupby("Cluster").size().rename("Customers").to_string())