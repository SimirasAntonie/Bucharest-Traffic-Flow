import kagglehub
import shutil
import os

print("Downloading Bucharest Traffic Flow Dataset (1.5GB) from Kaggle...")

# Download dataset to local cache
cache_path = kagglehub.dataset_download("stefanescustefania/bucharest-traffic-flow-dataset-btfd")

# Define source and destination
source_file = os.path.join(cache_path, "btfd.csv")
destination_file = os.path.join("data", "btfd.csv")

# Ensure the data directory exists
os.makedirs("data", exist_ok=True)

# Move/Copy the file to the project's data folder
print(f"Moving file to {destination_file}...")
shutil.copy(source_file, destination_file)

print("Download complete. You can now run the ETL pipeline.")
