import pandas as pd

# Fix file paths
customer_file = r"C:\job\Business_Case_customer_details.csv"
material_file = r"C:\job\Business_Case_material_details.csv"
order_file = r"C:\job\Business_Case_order_details.csv"

# Load CSVs
df_customer = pd.read_csv(customer_file, delimiter=";", encoding="utf-8")
df_material = pd.read_csv(material_file, delimiter=";", encoding="utf-8")
df_order = pd.read_csv(order_file, delimiter=";", encoding="utf-8", low_memory=False)

#  Drop completely empty columns
df_customer = df_customer.dropna(axis=1, how="all")
df_material = df_material.dropna(axis=1, how="all")
df_order = df_order.dropna(axis=1, how="all")

# Standardize column names
df_customer.columns = df_customer.columns.str.lower().str.replace(" ", "_")
df_material.columns = df_material.columns.str.lower().str.replace(" ", "_")
df_order.columns = df_order.columns.str.lower().str.replace(" ", "_")

# Convert ID columns to string
df_customer["customer_id"] = df_customer["customer_id"].astype(str)
df_material["material_id"] = df_material["material_id"].astype(str)
df_order["customer_id"] = df_order["customer_id"].astype(str)
df_order["material_id"] = df_order["material_id"].astype(str).str.lstrip("0")  # Remove leading zeros

# Preview bad dates before conversion
invalid_dates = df_order[~df_order["shop_ordertime"].str.match(r"\d{4}-\d{2}-\d{2}", na=False)]
print(f"️ Found {len(invalid_dates)} rows with potentially bad date formats in 'shop_ordertime'.")

# Optionally: Save them for review (optional debug)
# invalid_dates.to_csv(r"C:\job\bad_dates_debug.csv", index=False)

# Convert order time safely to timezone-unaware datetime
df_order["shop_ordertime"] = pd.to_datetime(df_order["shop_ordertime"], errors="coerce")
df_order["shop_ordertime"] = df_order["shop_ordertime"].dt.tz_localize(None)

# Drop rows with null dates (only if needed!)
initial_len = len(df_order)
df_order = df_order.dropna(subset=["shop_ordertime"])
print(f" Removed {initial_len - len(df_order)} rows with null dates after conversion.")

# Convert numeric columns in order table
numeric_columns = ["revenue", "qty_hl", "qty_flg", "qty"]
df_order[numeric_columns] = df_order[numeric_columns].apply(pd.to_numeric, errors="coerce")

# Fix 'product_group_id' to avoid Supabase error
df_material["product_group_id"] = pd.to_numeric(df_material["product_group_id"], errors="coerce")
df_material = df_material.dropna(subset=["product_group_id"])
df_material["product_group_id"] = df_material["product_group_id"].astype("Int64")

# Fill missing values
df_customer = df_customer.fillna("Unknown")
df_order["revenue"] = df_order["revenue"].fillna(0)

# Remove duplicates
df_customer = df_customer.drop_duplicates()
df_material = df_material.drop_duplicates()
df_order = df_order.drop_duplicates()

# Trim spaces
df_customer = df_customer.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
df_material = df_material.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
df_order = df_order.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

# Save cleaned data to Excel
output_file = r"C:\job\cleaned_business_case_data.xlsx"

with pd.ExcelWriter(output_file, engine="xlsxwriter") as writer:
    df_customer.to_excel(writer, sheet_name="Customer Details", index=False)
    df_material.to_excel(writer, sheet_name="Material Details", index=False)
    df_order.to_excel(writer, sheet_name="Order Details", index=False)

print(f"Data Cleaning Completed Successfully! Excel file saved at: {output_file}")
