'''
This file (Analyze_data.py) contains functions for data analysis. With read_data() function, this file loads the data from clean_data.py 
then runs the other functions: descriptive statistics, correlation analysis, volatility calculation, and rolling averages.'''

import pandas as pd
import os
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

def read_data():
    df = pd.read_csv('data/processed data/preprocessed_data.csv',
        parse_dates=['timestamp'])
    df.set_index('timestamp', inplace=True)
    return df

# Descriptive statistics
def descriptive_statistics():
    statistics = read_data().describe().round(2) # rounded in 2 decimal
    print("Descriptive Statistics:\n",statistics)

    return statistics
descriptive_statistics()

# Calculate the mean (average)
bitcoin_mean = read_data()['bitcoin_price'].mean().round(2)
tesla_mean = read_data()['tesla_price'].mean().round(2)
gold_mean = read_data()['gld_price'].mean().round(2)

# Calculate the median
bitcoin_median = round(read_data()['bitcoin_price'].median(), 2)
tesla_median   = round(read_data()['tesla_price'].median(), 2)
gold_median    = round(read_data()['gld_price'].median(), 2)

# Calculate the mode
bitcoin_mode = read_data()['bitcoin_price'].mode()[0].round(2)  # mode() returns a series, so I took the first value
tesla_mode = read_data()['tesla_price'].mode()[0].round(2)
gold_mode = read_data()['gld_price'].mode()[0].round(2)

print(f"Bitcoin - Mean: {bitcoin_mean}, Median: {bitcoin_median}, Mode: {bitcoin_mode}")
print(f"Tesla - Mean: {tesla_mean}, Median: {tesla_median}, Mode: {tesla_mode}")
print(f"Gold - Mean: {gold_mean}, Median: {gold_median}, Mode: {gold_mode}")

def select_columns_for_plotting(merged_data):
    # Select the columns to plot
    columns_to_plot = ['bitcoin_price', 'tesla_price', 'gld_price']
    
    return merged_data[columns_to_plot]

# Define correlation function
def correlation(merged_data):
    if merged_data is not None:
        # Calculate the correlation matrix
        correlation_matrix = merged_data[['bitcoin_price', 'tesla_price', 'gld_price']].corr().round(2)
    else:
        print("One or more datasets are missing, cannot proceed with analysis.")

    return correlation_matrix

# Volatility Analysis
def volatility(merged_data):
    '''
    The Volatility function calculates the logarithmic returns for Bitcoin, Tesla, and Gold prices.
	The log returns are then used to compute rolling volatility over a 30-day window. 
    The standard deviation of returns over a rolling window is annualized by multiplying by the square root of 360
    (the approximate number of trading days in this Database).'''

    # Calculate Log Returns (Normalized Returns)
    merged_data['bitcoin_returns'] = np.log(merged_data['bitcoin_price'] / merged_data['bitcoin_price'].shift(1))
    merged_data['tesla_returns'] = np.log(merged_data['tesla_price'] / merged_data['tesla_price'].shift(1))
    merged_data['gold_returns'] = np.log(merged_data['gld_price'] / merged_data['gld_price'].shift(1))

    # Calculate rolling volatility (30-day rolling window)
    rolling_window = 30 
    merged_data['bitcoin_volatility'] = merged_data['bitcoin_returns'].rolling(window=rolling_window).std() * np.sqrt(360)  # Annualized volatility
    merged_data['tesla_volatility'] = merged_data['tesla_returns'].rolling(window=rolling_window).std() * np.sqrt(360)
    merged_data['gold_volatility'] = merged_data['gold_returns'].rolling(window=rolling_window).std() * np.sqrt(360)

    # Return the volatility data
    return merged_data[['bitcoin_volatility', 'tesla_volatility', 'gold_volatility']]

def calculate_rolling_averages(merged_data):
    '''
    This function calculates rolling averages for the normalized price data of Bitcoin, Tesla, and Gold.
	It computes the 7-day and 30-day rolling averages for each asset, which smooths out short-term fluctuations and highlights longer-term 
    trends.'''

    # Calculate rolling averages (7-day and 30-day) for Bitcoin, Tesla, and Gold
    merged_data['bitcoin_7_day'] = merged_data['normalized_bitcoin_price'].rolling(window=7).mean()
    merged_data['bitcoin_30_day'] = merged_data['normalized_bitcoin_price'].rolling(window=30).mean()

    merged_data['tesla_7_day'] = merged_data['normalized_tesla_price'].rolling(window=7).mean()
    merged_data['tesla_30_day'] = merged_data['normalized_tesla_price'].rolling(window=30).mean()

    merged_data['gold_7_day'] = merged_data['normalized_gold_price'].rolling(window=7).mean()
    merged_data['gold_30_day'] = merged_data['normalized_gold_price'].rolling(window=30).mean()

    return merged_data

print('\nAll of the functions on this file ran and the preprocessed_data has been analyzed')