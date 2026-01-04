''' 
This file (get_data.py) retrieve raw data for Bitcoin, Tesla stock, and Gold prices for the past year. 
I used APIs and data sources, including the Alpha Vantage API for Bitcoin and yfinance library for Tesla and Gold prices.'''

import requests
import os  
import yfinance as yf 
import pandas as pd 
import json
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta

# Function to get Bitcoin data for the last year
def get_bitcoin_data():
    # My Alpha Vantage API key from: www.alphavantage.co
    api_key = 'JS6O3J608BMSIWOO'  # Limit: 25 Calls per day
    #api_key = "R1J5W7Z9H3CCL28X" # Alternative API key

    # Endpoint to get Bitcoin data
    url = f'https://www.alphavantage.co/query?function=DIGITAL_CURRENCY_DAILY&symbol=BTC&market=USD&apikey={api_key}'
    response = requests.get(url)
    data = response.json()

    # Make sure the Time Series response is not empty
    if 'Time Series (Digital Currency Daily)' not in data:
        print("Time Series data not found in the response.")
        return None

    time_series = data['Time Series (Digital Currency Daily)']

    # Convert the data to a pandas DataFrame
    df = pd.DataFrame(time_series).T  # Transpose the rows and columns of the DataFrame.
    df.columns = ['open', 'high', 'low', 'close', 'volume']

    # Convert the index to datetime
    df.index = pd.to_datetime(df.index)

    # Get the date one year ago from today
    last_year = datetime.now() - timedelta(days=365)

    # Filter to keep only the last year
    bitcoin_prices = df[df.index >= last_year]

    # Select the 'close' column only and keep the timestamp as index
    bitcoin_prices = bitcoin_prices[['close']]

    # Rename 'close' column to 'bitcoin_price', reset the index and rename 'index' to 'timestamp'
    bitcoin_prices = bitcoin_prices.rename(columns={'close': 'bitcoin_price'}).reset_index().rename(columns={'index': 'timestamp'})

    bitcoin_prices['timestamp'] = pd.to_datetime(bitcoin_prices['timestamp']) # Convert timestamp column to datetime format. make sure not string
    bitcoin_prices['timestamp'] = pd.to_datetime(bitcoin_prices['timestamp']).dt.tz_localize(None)  # remove timezone from a datetime

    return bitcoin_prices

'''
This file (get_data.py) retrieve raw data for Bitcoin, Tesla stock, and Gold prices for the past year.
I used APIs and data sources, including the Alpha Vantage API for Bitcoin and yfinance library for Tesla and Gold prices.'''

# Function to get Tesla stock data for the last year
def get_tesla_data():
    ticker = 'TSLA'  # Ticker for Tesla

    # Get the Tesla stock data for the last year
    tesla_data = yf.download(ticker, period='1y', interval='1d')  # yf.download() returns the result in DataFrame

    # Make sure Tesla Data is not empty
    if tesla_data.empty:
        print("Unable to Retrieve Tesla Data.")
        return None

    # Extract relevant data: timestamp and close price
    tesla_prices = tesla_data[['Close']].reset_index()
    tesla_prices.columns = ['timestamp', 'tesla_price']
    tesla_prices['timestamp'] = pd.to_datetime(tesla_prices['timestamp']) # Convert timestamp column to datetime format. make sure not string
    tesla_prices['timestamp'] = tesla_prices['timestamp'].dt.tz_localize(None)  # remove timezone from a datetime

    return tesla_prices

# Function to get Gold price per ounce for the last year
def get_gold_data():
    ticker = 'GC=F' # Ticker for Gold

    # get the Gold data for the last year
    gold_data = yf.download(ticker, period='1y', interval='1d', auto_adjust=True)

    # Make sure Gold Data is not empty
    if gold_data.empty:
        raise ValueError("Unable to retrieve GLD data.")

    gold_prices = gold_data[['Close']].reset_index()
    gold_prices.columns = ['timestamp', 'gld_price']

    gold_prices['timestamp'] = pd.to_datetime(gold_prices['timestamp']).dt.tz_localize(None)

    return gold_prices

# Make sure the 'raw_data' folder exists to save the files in
if not os.path.exists('data/raw_data'):
    os.makedirs('data/raw_data')

# get data for the last year
bitcoin_data = get_bitcoin_data()
tesla_data = get_tesla_data()
gold_data = get_gold_data()

# Check if Bitcoin data is available
if bitcoin_data is not None:
    # Sort the data by timestamp (descending)
    bitcoin_data = bitcoin_data.sort_values(by='timestamp', ascending=False)

    # Save the data to a CSV file
    bitcoin_data.to_csv('data/raw_data/bitcoin_data_last_Year.csv', index=False)  # Don't want to save the index column

    # Print the first/last rows of the data
    print("Bitcoin price data for the last year:\n")
    print(bitcoin_data.head(1))
    print(bitcoin_data.tail(1))
else:
    print("No Bitcoin data available.")

# Check if Tesla data is available
if tesla_data is not None:
    # Save the raw data to a CSV file
    tesla_data.to_csv('data/raw_data/tesla_data_last_Year.csv', index=False)

    # Print the first/last rows of the data
    print("\nTesla stock data for the last Year:\n")
    print(tesla_data.head(1))
    print(tesla_data.tail(1))
else:
    print("No Tesla data available.")

# Check if Gold data is available
if gold_data is not None:
    # Save the raw data to a CSV file
    gold_data.to_csv('data/raw_data/gold_data_last_Year.csv', index=False)

    # Print the first/last rows of the data
    print("\nGold price data for the last Year:\n")
    print(gold_data.head(1))
    print(gold_data.tail(1))
else:
    print("No Gold data available.")

print("All data have been retrived and saved in the raw_data folder (same path)")