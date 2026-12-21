import pandas as pd
import numpy as np
import time
from pathlib import Path

DATA_FILE = Path(__file__).parent / "retail_sales.csv"

def create_dataset():
    if not DATA_FILE.exists():
        data = {
            "OrderID": [101, 102, 103, 104, 105, 106, 106],
            "Product": ["Laptop", "Mouse", "Keyboard", "Monitor",
                        "Mouse", "Laptop", "Laptop"],
            "Category": ["Electronics", "Accessories", "Accessories",
                         "Electronics", "Accessories", "Electronics",
                         "Electronics"],
            "Quantity": [2, 5, 3, 1, None, 1, 1],
            "Price": [55000, 500, 1200, 12000, 500, 55000, 55000],
            "Sales": [110000, 2500, 3600, 12000, 2500, 55000, 55000]
        }
        pd.DataFrame(data).to_csv(DATA_FILE, index=False)

def main():
    create_dataset()
    df = pd.read_csv(DATA_FILE)

    print("ORIGINAL DATASET")
    print(df)
    print("\nDATASET INFORMATION")
    df.info()
    print("\nMISSING VALUES")
    print(df.isnull().sum())

    # Remove duplicate records.
    df = df.drop_duplicates()

    # Fill missing quantity with the median.
    df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())

    # Correct data types.
    df["Quantity"] = df["Quantity"].astype(int)
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
    df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

    print("\nCLEANED DATA")
    print(df)

    # Filter and sort records.
    high_sales = df[df["Sales"] >= 10000]
    sorted_data = df.sort_values(by="Sales", ascending=False)

    print("\nSALES OF 10000 OR MORE")
    print(high_sales[["OrderID", "Product", "Sales"]])
    print("\nSORTED BY SALES")
    print(sorted_data[["OrderID", "Product", "Sales"]])

    # Group and aggregate data.
    summary = df.groupby("Category").agg(
        Total_Quantity=("Quantity", "sum"),
        Total_Sales=("Sales", "sum"),
        Average_Sales=("Sales", "mean")
    )
    print("\nCATEGORY-WISE SUMMARY")
    print(summary)

    # Compare NumPy vectorised calculation with a Python loop.
    values = np.arange(1, 100001)

    start = time.perf_counter()
    vector_result = values * values
    vector_time = time.perf_counter() - start

    start = time.perf_counter()
    loop_result = []
    for value in values:
        loop_result.append(value * value)
    loop_time = time.perf_counter() - start

    print("\nNUMPY VS PYTHON LOOP")
    print("Results are equal:", np.array_equal(vector_result, loop_result))
    print(f"NumPy vectorised time: {vector_time:.6f} seconds")
    print(f"Python loop time: {loop_time:.6f} seconds")

if __name__ == "__main__":
    main()
