import pandas as pd
from sqlalchemy import create_engine
import time

DB_USER = 'user'
DB_PASS = 'password'
DB_HOST = 'localhost'
DB_PORT = '5432'
DB_NAME = 'database_name'

engine = create_engine(f'postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}')

#csv_file = 'data/btfd.csv'

# Default to sample for easy testing
csv_file = 'data/sample.csv'

# Process in chunks to prevent memory overflow on 1.5GB dataset
chunk_size = 100000  

print("Starting ETL pipeline...")
start_time = time.time()
total_rows = 0

try:
    for chunk in pd.read_csv(csv_file, chunksize=chunk_size):
        
        chunk = chunk.rename(columns={
            'sourceUpdated': 'sourceupdated',
            'description': 'description',
            'length': 'length_m',
            'points': 'points',
            'freeFlow': 'freeflow_mps',
            'speed': 'speed_mps',
            'jamFactor': 'jamfactor',
            'confidence': 'confidence'
        })
        
        chunk['sourceupdated'] = pd.to_datetime(chunk['sourceupdated'])
        chunk.to_sql(name='bucharesttraffic', con=engine, if_exists='append', index=False)
        
        total_rows += len(chunk)
        print(f"Inserted {total_rows:,} rows...")

    end_time = time.time()
    minutes = round((end_time - start_time) / 60, 2)
    print(f"ETL pipeline completed. Inserted {total_rows:,} rows in {minutes} minutes.")

except Exception as e:
    print(f"Pipeline error: {e}")