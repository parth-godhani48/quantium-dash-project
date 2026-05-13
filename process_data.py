import pandas as pd
import glob

# Get all CSV files from data folder
files = glob.glob("data/*.csv")

all_data = []

for file in files:
    # Read CSV
    df = pd.read_csv(file)

    # Keep only Pink Morsels
    df = df[df["product"] == "pink morsel"]

    # Remove $ sign and convert price to float
    df["price"] = df["price"].replace("[$,]", "", regex=True).astype(float)

    # Create Sales column
    df["Sales"] = df["quantity"] * df["price"]

    # Keep only required columns
    df = df[["Sales", "date", "region"]]

    # Rename columns
    df.columns = ["Sales", "Date", "Region"]

    # Add to list
    all_data.append(df)

# Combine all CSV data
final_df = pd.concat(all_data)

# Save final output
final_df.to_csv("formatted_sales_data.csv", index=False)

print("formatted_sales_data.csv created successfully!")