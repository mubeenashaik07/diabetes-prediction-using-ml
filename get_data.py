import pandas as pd

# Load diabetes dataset
data = pd.read_csv("diabetes.csv")

print("Dataset loaded successfully!")
print(data.head())
print("\nDataset shape:", data.shape)

# Save a copy of the raw data
data.to_csv("raw_data.csv", index=False)

print("Raw data saved successfully!")