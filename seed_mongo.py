import csv
from pathlib import Path
import os

from pymongo import MongoClient # type: ignore

CSV_PATH = Path(os.getenv("CSV_PATH"))

def seed_mongo():
    with CSV_PATH.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=1):
            product = {
                "internalProductId": row["Internal Product ID"].strip(),
                "productName": row["Product Name"].strip(),
                "categoryName": row["Category"].strip(),
                "internalSupplierId": row["Internal Supplier ID"].strip(),
                "price": float(row["Price"]),
                "discount": to_float_or_none(row["Discount"]),
                "taxRate": to_float_or_none(row["Tax Rate"]),
                "stockLevel": int(row["Stock Level"]),
                "shippingCost": float(row["Shipping Cost"]),
                "shippingMethod": row["Shipping Method"].strip(),
                "returnRate": to_float_or_none(row["Return Rate"]),
                "seasonality": row["Seasonality"].strip(),
                "popularityIndex": to_float_or_none(row["Popularity Index"]),
                "customerAgeGroup": row["Customer Age Group"].strip(),
                "customerLocation": row["Customer Location"].strip(),
                "customerGender": row["Customer Gender"].strip()
            }

            client = MongoClient(os.getenv("MONGODB_URI"))
            db = client[os.getenv("MONGODB_DB_NAME")]
            products_collection = db["products"]

            products_collection.insert_one(product)

            if i % 100 == 0:
                print(f"{i}")

def to_float_or_none(value: str):
    value = value.strip()
    if value == "":
        return None
    return float(value)

try:
    seed_mongo()
    print("Mongo seeding completed successfully.")
except Exception as e:
    print(f"Error during MongoDB seeding: {e}")
    raise e