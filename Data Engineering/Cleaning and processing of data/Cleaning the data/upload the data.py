import pandas as pd
from sqlalchemy import create_engine

# Database connection info
user = 'postgres'
password = '2000'
host = 'localhost'
port = '5432'
database = 'business_dashboard_db'

# Create SQLAlchemy engine
engine = create_engine(f'postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}')

# Load cleaned customer data
csv_path = r'C:\job\customer_details.csv'
df = pd.read_csv(csv_path)

# Upload to PostgreSQL
df.to_sql('customers', engine, if_exists='append', index=False)

print("Customers data uploaded successfully!")
