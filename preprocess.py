
#  Data Preprocessing for Superstore Dataset
# Cleans, encodes, and scales data, then saves data_preprocessed.csv

import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler

def main():
    input_file = "data_raw.csv"

    try:
        # Load the raw data
        df = pd.read_csv(input_file)
        print(f"Loaded data_raw.csv: {df.shape[0]} rows, {df.shape[1]} columns")

        # Data Cleaning
        # Remove duplicates
        before = df.shape[0]
        df = df.drop_duplicates()
        after = df.shape[0]
        print(f" Removed {before - after} duplicate rows")

        # Handle missing values
        df = df.fillna(df.mean(numeric_only=True))  # for numeric columns
        df = df.fillna("Unknown")  # for categorical columns

        # 🔁 Feature Transformation
        label_enc = LabelEncoder()

        # Encode all categorical columns
        for col in df.select_dtypes(include=['object']).columns:
            df[col] = label_enc.fit_transform(df[col])
            print(f" Encoded column: {col}")

        # Scale numeric columns
        scaler = StandardScaler()
        numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
        df[numeric_cols] = scaler.fit_transform(df[numeric_cols])
        print(f"Scaled {len(numeric_cols)} numeric columns")

        # Optional Dimensionality Reduction (Example)

        if len(df.columns) > 10:
            df = df.iloc[:, :10]  # keep first 10 columns to simplify
            print("Reduced to 10 columns for simplicity")

       
        # Save the preprocessed data
 
        df.to_csv("data_preprocessed.csv", index=False)
        print("Data preprocessing complete! Saved as data_preprocessed.csv")

    except FileNotFoundError:
        print("Error: data_raw.csv not found. Please run ingest.py first.")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
