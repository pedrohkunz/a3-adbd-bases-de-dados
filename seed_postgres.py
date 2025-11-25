import csv
from pathlib import Path
import os

import psycopg2 # type: ignore

CSV_PATH = Path(os.getenv("CSV_PATH"))

def seed_postgres():
    conn = psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        port=os.getenv("POSTGRES_PORT"),
        dbname=os.getenv("POSTGRES_DB_NAME"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
    )

    cur = conn.cursor()

    category_cache = {}
    supplier_cache = set()
    with CSV_PATH.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for i, row in enumerate(reader, start=1):
            category_name = row["Category"].strip()
            if category_name not in category_cache:
                cur.execute(
                    """
                    INSERT INTO categories (name)
                    VALUES (%s)
                    ON CONFLICT (name) DO UPDATE SET name = EXCLUDED.name
                    RETURNING category_id;
                    """,
                    (category_name,),
                )
                category_id = cur.fetchone()[0]
                category_cache[category_name] = category_id
            else:
                category_id = category_cache[category_name]

            internal_supplier_id = row["Internal Supplier ID"].strip()
            if internal_supplier_id not in supplier_cache:
                cur.execute(
                    """
                    INSERT INTO suppliers (internal_supplier_id)
                    VALUES (%s)
                    ON CONFLICT (internal_supplier_id) DO NOTHING;
                    """,
                    (internal_supplier_id,),
                )
                supplier_cache.add(internal_supplier_id)

            internal_product_id = row["Internal Product ID"].strip()
            product_name = row["Product Name"].strip()

            price = float(row["Price"])
            discount = to_float_or_none(row["Discount"])
            tax_rate = to_float_or_none(row["Tax Rate"])
            stock_level = int(row["Stock Level"])

            shipping_cost = float(row["Shipping Cost"])
            shipping_method = row["Shipping Method"].strip()
            return_rate = to_float_or_none(row["Return Rate"])

            seasonality = row["Seasonality"].strip()
            popularity_index = to_float_or_none(row["Popularity Index"])

            customer_age_group = row["Customer Age Group"].strip()
            customer_location = row["Customer Location"].strip()
            customer_gender = row["Customer Gender"].strip()

            cur.execute("""
                SELECT supplier_id
                FROM suppliers
                WHERE internal_supplier_id = %s;
            """, (internal_supplier_id,))

            supplier_row = cur.fetchone()
            supplier_id = supplier_row[0]
            
            cur.execute(
                """
                INSERT INTO products (
                    internal_product_id,
                    product_name,
                    category_id,
                    supplier_id,
                    price,
                    discount,
                    tax_rate,
                    stock_level,
                    shipping_cost,
                    shipping_method,
                    return_rate,
                    seasonality,
                    popularity_index,
                    customer_age_group,
                    customer_location,
                    customer_gender
                )
                VALUES (
                    %s, %s, %s, %s,
                    %s, %s, %s, %s,
                    %s, %s, %s, %s,
                    %s, %s, %s, %s
                )
                ON CONFLICT (internal_product_id) DO NOTHING;
                """,
                (
                    internal_product_id,
                    product_name,
                    category_id,
                    supplier_id,
                    price,
                    discount,
                    tax_rate,
                    stock_level,
                    shipping_cost,
                    shipping_method,
                    return_rate,
                    seasonality,
                    popularity_index,
                    customer_age_group,
                    customer_location,
                    customer_gender,
                ),
            )

            if i % 100 == 0:
                print(f"{i}")

    conn.commit()
    cur.close()
    conn.close()

def to_float_or_none(value: str):
    value = value.strip()
    if value == "":
        return None
    return float(value)

try:
    seed_postgres()
    print("Postgres seeding completed successfully.")
except Exception as e:
    print(f"An error occurred during Postgres seeding: {e}")