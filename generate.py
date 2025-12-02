import pandas as pd
import numpy as np
import os
import random
import json

# CONFIG
NUM_FILES = 50
ROWS_PER_FILE = 200
FLAGS_TOTAL = 3
OUTPUT_FOLDER = "ecommerce_data"

# Create folder
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Simulated data function
def generate_fake_data(n):
    return pd.DataFrame({
        "order_id": np.arange(1, n+1),
        "customer_id": np.random.randint(1000, 5000, n),
        "product": np.random.choice(
            ["Keyboard", "Mouse", "Laptop", "Monitor", "Headphones"], n
        ),
        "price": np.round(np.random.uniform(10, 1500, n), 2),
        "quantity": np.random.randint(1, 5, n),
        "country": np.random.choice(["US", "UK", "BR", "CA", "AU"], n)
    })

# Choose 3 total random flag positions
flag_positions = []
for _ in range(FLAGS_TOTAL):
    random_file = random.randint(1, NUM_FILES)
    random_row = random.randint(0, ROWS_PER_FILE - 1)
    random_column = random.choice(
        ["order_id", "customer_id", "product", "price", "quantity", "country"]
    )
    flag_positions.append({
        "file": f"file_{random_file}.xlsx",
        "row": random_row,
        "column": random_column
    })

# Track flag placements
flags_record = {pos["file"]: [] for pos in flag_positions}

# Generate files
for file_index in range(1, NUM_FILES + 1):
    df = generate_fake_data(ROWS_PER_FILE)
    filename = f"file_{file_index}.xlsx"

    # Insert flags that belong to this file
    for pos in flag_positions:
        if pos["file"] == filename:
            df.at[pos["row"], pos["column"]] = "flag"
            flags_record[filename].append({
                "row": pos["row"],
                "column": pos["column"]
            })

    df.to_excel(f"{OUTPUT_FOLDER}/{filename}", index=False)

# Save flag index
with open(f"{OUTPUT_FOLDER}/flag_index.json", "w") as f:
    json.dump(flags_record, f, indent=4)

print("Done! 50 files created with ONLY 3 flags total.")
