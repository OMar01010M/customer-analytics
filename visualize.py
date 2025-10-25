# Visualization for Superstore Dataset
# Creates and saves a correlation heatmap as summary_plot.png

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def main():
    input_file = "data_preprocessed.csv"

    try:
        # Load the preprocessed data
        df = pd.read_csv(input_file)
        print(f"Loaded {input_file} successfully with {df.shape[0]} rowsnd {df.shape[1]} columns.")

        # Create a correlation heatmap
        numeric_df = df.select_dtypes(include=["int64", "float64"])
        correlation = numeric_df.corr()

        plt.figure(figsize=(10, 8))
        sns.heatmap(correlation, annot=True, cmap="coolwarm", fmt=".2f")
        plt.title("Correlation Heatmap — Superstore Dataset", fontsize=14)
        plt.tight_layout()

        # Save the plot
        plt.savefig("summary_plot.png")
        plt.close()

        print(" summary_plot.png created successfully!")

    except FileNotFoundError:
        print(" Error: data_preprocessed.csv not found. Please run preprocess.py first.")
    except Exception as e:
        print(f" Unexpected error: {e}")

if __name__ == "__main__":
    main()
