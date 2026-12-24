import os
import pandas as pd

def create_sample_data(output_dir: str = "data") -> None:
    """Generates sample e-commerce CSV files with deliberate edge-case anomalies."""
    os.makedirs(output_dir, exist_ok=True)

    customers = pd.DataFrame([
        {"customer_id": 101, "name": "Maya Lin", "state": "CA"},
        {"customer_id": 102, "name": "Devon Brooks", "state": "TX"},
        {"customer_id": 103, "name": "Elena Rostova", "state": "NY"},
    ])

    # Deliberate Bug #1: Product P03 has a NULL (None) unit_price
    products = pd.DataFrame([
        {"product_id": "P01", "product_name": "Mechanical Keyboard", "unit_price": 120.00},
        {"product_id": "P02", "product_name": "USB-C Dock", "unit_price": 85.00},
        {"product_id": "P03", "product_name": "Webcam Cover", "unit_price": None},
    ])

    # Deliberate Bug #2: order_id 5002 is duplicated in the raw export
    # Deliberate Bug #3: order_id 5004 is recorded in UTC (next day) instead of PST
    orders = pd.DataFrame([
        {"order_id": 5001, "customer_id": 101, "product_id": "P01", "quantity": 1, "order_timestamp": "2026-10-01 14:20:00-07:00"},
        {"order_id": 5002, "customer_id": 102, "product_id": "P02", "quantity": 2, "order_timestamp": "2026-10-01 18:05:00-07:00"},
        {"order_id": 5002, "customer_id": 102, "product_id": "P02", "quantity": 2, "order_timestamp": "2026-10-01 18:05:00-07:00"},
        {"order_id": 5003, "customer_id": 103, "product_id": "P03", "quantity": 3, "order_timestamp": "2026-10-02 09:15:00-07:00"},
        {"order_id": 5004, "customer_id": 101, "product_id": "P01", "quantity": 1, "order_timestamp": "2026-10-02 05:30:00+00:00"},
    ])

    customers.to_csv(f"{output_dir}/customers.csv", index=False)
    products.to_csv(f"{output_dir}/products.csv", index=False)
    orders.to_csv(f"{output_dir}/orders.csv", index=False)
    print(f"Sample CSVs successfully generated in '{output_dir}/'.")

if __name__ == "__main__":
    create_sample_data()

