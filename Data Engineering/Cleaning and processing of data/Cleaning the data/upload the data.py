import os
import pandas as pd
from sqlalchemy import create_engine

# Database connection info — read from environment (never hard-code credentials)
user     = os.environ.get('PGUSER', 'postgres')
password = os.environ.get('PGPASSWORD', '')
host     = os.environ.get('PGHOST', 'localhost')
port     = os.environ.get('PGPORT', '5432')
database = os.environ.get('PGDATABASE', 'business_dashboard_db')

# Create SQLAlchemy engine
engine = create_engine(f'postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}')

# Load cleaned customer data
csv_path = r'C:\job\customer_details.csv'
df = pd.read_csv(csv_path)

# Upload to PostgreSQL
df.to_sql('customers', engine, if_exists='append', index=False)

print("Customers data uploaded successfully!")
