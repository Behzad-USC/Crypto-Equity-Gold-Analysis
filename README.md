## Overview
Analysis of Price Movements, Volatility, and Correlations between Bitcoin, Tesla Stock, and Gold.<br>
This project compares the Bitcoin Price, Tesla Stock Price, and Gold Price per ounce over a one-year period.

## Academic Context
This project was completed as part of DSCI 510 – Principles of Programming for Data Science at the University of Southern California. The assignment specification and starter code were provided by the course instructor. All implementation and logic are my own.

## Files
Crypto-Equity-Gold-Analysis.ipynb: Contains implementations of all required functions

## Implementations
- Part 1: Getting the appropriate Data<br>
This part of the code retrieve raw data for Bitcoin, Tesla stock, and Gold prices for the past year.<br>
I used APIs and data sources, including the Alpha Vantage API for Bitcoin and yfinance library for Tesla and Gold prices.

- Part 2: cleaning the Data<br>
This part is to clean and preprocess the raw data fetched in the previous step. It also, handles missing data, detects and removes outliers, normalizes the data, and merges multiple data sources into a synchronized format.

- Part 3: Analyzing the Data<br>
This part contains functions for data analysis. With read_data() function, this file loads the data from clean_data.py 
then runs the other functions: descriptive statistics, correlation analysis, volatility calculation, and rolling averages.

- Part 4: Visualizing the Result<br>
This part generates and saves visualizations (histograms, correlation heatmaps, volatility plots, etc.) based on the computation from analyze_data.py then saves them as files in the specified formats (png) inside a directory named results.
