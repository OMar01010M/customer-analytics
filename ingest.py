
import pandas as pd
import os

def main():
    # Define default dataset name
    dataset_path = "Sample - Superstore.csv"

    # Check if the file exists
    if not os.path.exists(dataset_path):
        print(f"Dataset file not found: {dataset_path}")
        print("Please make sure 'Sample - Superstore.csv' is in the same folder as this script.")
        return

    try:
        # Try reading the dataset (with fallback encoding)
        try:
            df = pd.read_csv(dataset_path, encoding='utf-8')
        except UnicodeDecodeError:
            df = pd.read_csv(dataset_path, encoding='latin1')

        print("Successfully loaded dataset!")
        print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}\n")

        # Display the first few columns for confirmation
        print("Columns found:")
        for col in df.columns:
            print(f"  - {col}")
        print("\n")

        # Check for missing values
        missing = df.isnull().sum().sum()
        print(f"Missing values in dataset: {missing}")

        # Save a raw copy
        df.to_csv("data_raw.csv", index=False)
        print("\nRaw dataset saved as data_raw.csv")

    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
