# K-Means Clustering for Superstore Dataset
# Applies K-Means on selected numeric features and saves cluster counts.

import pandas as pd
from sklearn.cluster import KMeans

def main():
    input_file = "data_preprocessed.csv"

    try:
        # Load preprocessed data
        df = pd.read_csv(input_file)
        print(f"Loaded {input_file} successfully.")

        # Select numeric columns for clustering
        numeric_df = df.select_dtypes(include=["int64", "float64"])

        # Use a subset of relevant features if available
        features = ["Sales", "Profit", "Discount", "Quantity"]
        existing_features = [col for col in features if col in numeric_df.columns]

        if len(existing_features) == 0:
            # Fallback: use all numeric columns if expected ones are missing
            X = numeric_df
            print("Expected columns not found. Using all numeric features instead.")
        else:
            X = numeric_df[existing_features]
            print(f"Using features for clustering: {existing_features}")

        # Apply K-Means Clustering
        kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
        df["Cluster"] = kmeans.fit_predict(X)

        # Count samples per cluster
        cluster_counts = df["Cluster"].value_counts().sort_index()
        print("Samples per cluster:")
        print(cluster_counts)

        # Save the counts to clusters.txt
        with open("clusters.txt", "w") as f:
            f.write("Number of samples per cluster:\n")
            f.write(str(cluster_counts))
        print("Cluster results saved as clusters.txt")

    except FileNotFoundError:
        print("data_preprocessed.csv not found. Please run preprocess.py first.")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
