# Analytics for Superstore Dataset
# Generates three textual insights and saves them as .txt files.

import pandas as pd

def main():
    input_file = "data_preprocessed.csv"

    try:
        df = pd.read_csv(input_file)
        print(f"Loaded {input_file} successfully.")

        # Insight 1 — Average sales per region
        if 'Region' in df.columns:
            avg_sales_region = df.groupby('Region')['Sales'].mean().sort_values(ascending=False)
            insight1 = "Average Sales per Region:\n" + str(avg_sales_region)
        else:
            insight1 = "Region column not found after preprocessing."
        with open("insight1.txt", "w") as f:
            f.write(insight1)
        print("insight1.txt created!")

        # Insight 2 — Top 5 sub-categories by average profit
        if 'Sub-Category' in df.columns:
            avg_profit_subcat = df.groupby('Sub-Category')['Profit'].mean().sort_values(ascending=False).head(5)
            insight2 = "Top 5 Sub-Categories by Average Profit:\n" + str(avg_profit_subcat)
        else:
            insight2 = "Sub-Category column not found after preprocessing."
        with open("insight2.txt", "w") as f:
            f.write(insight2)
        print("insight2.txt created!")

        # Insight 3 — Correlation between Discount and Profit
        if 'Discount' in df.columns and 'Profit' in df.columns:
            correlation = df['Discount'].corr(df['Profit'])
            insight3 = f"Correlation between Discount and Profit: {correlation:.4f}"
        else:
            insight3 = "Discount or Profit column missing after preprocessing."
        with open("insight3.txt", "w") as f:
            f.write(insight3)
        print("insight3.txt created!")

        print("\nAll insights generated successfully!")

    except FileNotFoundError:
        print("data_preprocessed.csv not found. Please run preprocess.py first.")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
