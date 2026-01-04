'''
This file (clean_data.py) is to clean and preprocess the raw data fetched in the previous step. It also, handles missing data,
detects and removes outliers, normalizes the data, and merges multiple data sources into a synchronized format.'''

import pandas as pd
import os
from scipy import stats
from sklearn.preprocessing import MinMaxScaler

# Load the CSV files into DataFrames
bitcoin_data = pd.read_csv('data/raw_data/bitcoin_data_last_Year.csv')
tesla_data = pd.read_csv('data/raw_data/tesla_data_last_Year.csv')
gold_data = pd.read_csv('data/raw_data/gold_data_last_Year.csv')

# Check if there are any missing values in the DataFrame
def check_missing_values(data, data_name):
    missing_values = data.isnull().sum().sum()

    if missing_values > 0:
        print(f'There are {missing_values} missing values in {data_name} data\n')
    else:
        print(f'There is no missing values in {data_name} data\n')

check_missing_values(bitcoin_data, 'Bitcoin')
check_missing_values(tesla_data, 'Tesla')
check_missing_values(gold_data, 'Gold')

# Calculate the Z-scores for Bitcoin, Tesla and Gold stock prices
bitcoin_data['bitcoin_z_score'] = stats.zscore(bitcoin_data['bitcoin_price'])
tesla_data['tesla_z_score'] = stats.zscore(tesla_data['tesla_price'])
gold_data['gold_z_score'] = stats.zscore(gold_data['gld_price'])

# Set a threshold for outlier detection (outliers: Z-score > 3 or < -3)
bitcoin_data = bitcoin_data[bitcoin_data['bitcoin_z_score'].abs() <= 3]
tesla_data = tesla_data[tesla_data['tesla_z_score'].abs() <= 3]
gold_data = gold_data[gold_data['gold_z_score'].abs() <= 3]

# Print the price ranges rounded to 2 decimal places
print("Bitcoin Price Range: ", round(bitcoin_data['bitcoin_price'].min(), 2), " to ", round(bitcoin_data['bitcoin_price'].max(), 2), '\n')
print("Tesla Price Range: ", round(tesla_data['tesla_price'].min(), 2), " to ", round(tesla_data['tesla_price'].max(), 2), '\n')
print("Gold Price Range: ", round(gold_data['gld_price'].min(), 2), " to ", round(gold_data['gld_price'].max(), 2), '\n')

scaler = MinMaxScaler()
# Normalize Bitcoin, Tesla and gold stock prices
bitcoin_data['normalized_bitcoin_price'] = scaler.fit_transform(bitcoin_data[['bitcoin_price']])
tesla_data['normalized_tesla_price'] = scaler.fit_transform(tesla_data[['tesla_price']])
gold_data['normalized_gold_price'] = scaler.fit_transform(gold_data[['gld_price']])

# Synchronize date by timestamp (Used outer join to keep all of the dates and fill the NaNs with data)
merged_data = pd.merge(bitcoin_data, tesla_data, on='timestamp', how='outer')
merged_data = pd.merge(merged_data, gold_data, on='timestamp', how='outer')
merged_data

# Check for any missing values in the merged DataFrame
print(f'Befor filling values with data, there is total of {merged_data.isnull().sum().sum()} missing values in merged_data data\n')
print(f'Descrption of missing values:\n{merged_data.isnull().sum()}')

# Fill the missing values using Backward-fill and Forward_fill
merged_data = merged_data.bfill()
merged_data = merged_data.ffill()

# Check for any remaining missing values
print(f'\nAfter filling values with data, there are total of {merged_data.isnull().sum().sum()} missing values in merged_data data\n')

# Remove Duplicates based on timestamp
merged_data = merged_data.drop_duplicates(subset='timestamp')

# Check for duplicates in DataFrame
print(f'After dropping duplicats, there are total of {merged_data.duplicated().sum().sum()} duplicate values in merged_data data\n')

# View the First/Last rows of the synchronized data
print('The first row of the DataBase:\n',merged_data.head(1), '\n')
print('The last row of the DataBase:\n',merged_data.tail(1), '\n')

# Make sure the 'data' folder exists to save the preprocessed_data files in
if not os.path.exists('data/processed data'):
    os.makedirs('data/processed data')

# Save preprocessed data
merged_data.to_csv('data/processed data/preprocessed_data.csv', index=False)

print('\nAll data have been cleaned, preprocessed and saved in the data folder (same path)')