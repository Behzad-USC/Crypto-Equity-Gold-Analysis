'''
This file (Visualize-result) generates and saves visualizations (histograms, correlation heatmaps, volatility plots, etc.) 
based on the computation from analyze_data.py then saves them as files in the specified formats (png) inside a directory named results.'''

import os
import matplotlib.pyplot as plt
import seaborn as sns
from analyze_data import read_data, select_columns_for_plotting, correlation, volatility, calculate_rolling_averages

merged_data = read_data()

# Pass merged_data as argument to functions that depend on it
columns_to_plot = select_columns_for_plotting(merged_data)
correlation_matrix = correlation(merged_data)
volatility(merged_data)
merged_data = calculate_rolling_averages(merged_data)

# Plot histograms
def plot_histograms():
    # Select the columns to plot
    columns_to_plot = ['bitcoin_price', 'tesla_price', 'gld_price']

    # Plot histogram for each column
    merged_data[columns_to_plot].hist(bins='auto', figsize=(12, 8), edgecolor='black')

    # Add title for plot
    plt.suptitle('Histograms of Bitcoin Price, Tesla Price, and Gold Price')

# Plot correlation
def plot_correlation():
    # Plot the correlation matrix using a heatmap
    plt.figure(figsize=(8, 6))  # Set the figure size
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt='.2f', cbar=True, 
            xticklabels=['Bitcoin', 'Tesla', 'Gold'], yticklabels=['Bitcoin', 'Tesla', 'Gold'])

    plt.title('Correlation Matrix of Bitcoin, Tesla, and Gold Prices', fontsize=12)

# Plot volatility
def plot_volatility():
    # Plot the volatility data
    plt.figure(figsize=(12, 8))
    plt.plot(merged_data.index, merged_data['bitcoin_volatility'], label='Bitcoin Volatility', color='blue')
    plt.plot(merged_data.index, merged_data['tesla_volatility'], label='Tesla Volatility', color='orange')
    plt.plot(merged_data.index, merged_data['gold_volatility'], label='Gold Volatility', color='red')
    plt.title('30-Day Rolling Volatility (Annualized) of Bitcoin, Tesla, and Gold')
    plt.xlabel('Date')
    plt.ylabel('Volatility')
    plt.grid(True)
    plt.legend()

# Plot time series
def plot_time_series():    
    plt.figure(figsize=(14, 8))

    # Plot each asset's normalized price over time
    plt.plot(merged_data.index, merged_data['normalized_bitcoin_price'], label='Bitcoin', color='orange', lw=2)
    plt.plot(merged_data.index, merged_data['normalized_tesla_price'], label='Tesla', color='blue', lw=2)
    plt.plot(merged_data.index, merged_data['normalized_gold_price'], label='Gold', color='green', lw=2)

    # Title and labels
    plt.title("Bitcoin, Tesla, and Gold Normalized Prices Over Time", fontsize=16)
    plt.xlabel("Time", fontsize=12)
    plt.ylabel("Price", fontsize=12)
    plt.grid(True)
    plt.legend()

# Scatter plot between Bitcoin and Tesla
def plot_bitcoin_tesla_scatter():
    # Create the scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(merged_data['normalized_bitcoin_price'], merged_data['normalized_tesla_price'], alpha=0.5, color='blue')

    # Title and labels
    plt.title("Bitcoin vs Tesla Normalized Price", fontsize=16)
    plt.xlabel("Bitcoin", fontsize=12)
    plt.ylabel("Tesla", fontsize=12)
    plt.grid(True)

# Scatter plot between Bitcoin and Gold
def plot_bitcoin_gold_scatter():
    # Create the scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(merged_data['normalized_bitcoin_price'], merged_data['normalized_gold_price'], alpha=0.5, color='green')

    # Title and labels
    plt.title("Bitcoin vs Gold Normalized Price", fontsize=16)
    plt.xlabel("Bitcoin", fontsize=12)
    plt.ylabel("Gold", fontsize=12)
    plt.grid(True)

def plot_rolling_averages():
    calculate_rolling_averages(merged_data)
    plt.figure(figsize=(14, 8))

    # Bitcoin
    plt.plot(merged_data.index, merged_data['bitcoin_7_day'], label='Bitcoin 7-day Rolling Average', color='orange', linestyle='--')
    plt.plot(merged_data.index, merged_data['bitcoin_30_day'], label='Bitcoin 30-day Rolling Average', color='orange', lw=2)

    # Tesla
    plt.plot(merged_data.index, merged_data['tesla_7_day'], label='Tesla 7-day Rolling Average', color='blue', linestyle='--')
    plt.plot(merged_data.index, merged_data['tesla_30_day'], label='Tesla 30-day Rolling Average', color='blue', lw=2)

    # Gold
    plt.plot(merged_data.index, merged_data['gold_7_day'], label='Gold 7-day Rolling Average', color='green', linestyle='--')
    plt.plot(merged_data.index, merged_data['gold_30_day'], label='Gold 30-day Rolling Average', color='green', lw=2)

    # Title and labels
    plt.title("Rolling Averages of Bitcoin, Tesla, and Gold Normalized Prices", fontsize=16)
    plt.xlabel("Time", fontsize=12)
    plt.ylabel("Price", fontsize=12)
    plt.legend()
    plt.grid(True)

# Create the results directory if it doesn't exist
def create_results_directory():
    if not os.path.exists('results'):
        os.makedirs('results')

# Save plot function
def save_plot(plot_function, filename):
    # Calls a plot function and saves the figure.
    plot_function()
  
    # Make sure saving in correct path 
    save_path = os.path.join("results", filename)
    print(f"Saving plot to {save_path}...")
    plt.savefig(save_path)

    # Close the figure to avoid displaying it here
    plt.close()

def main():
    # Create the results directory if it doesn't exist
    create_results_directory()

    # Generate and save visualizations
    save_plot(plot_histograms, 'price_histograms.png')
    save_plot(plot_correlation, 'correlation_Matrix.png')
    save_plot(plot_volatility, 'volatility_plot.png')
    save_plot(plot_time_series, 'plot_time_series.png')
    save_plot(plot_bitcoin_tesla_scatter, 'bitcoin_tesla_scatter.png')
    save_plot(plot_bitcoin_gold_scatter, 'bitcoin_gold_scatter.png')
    save_plot(plot_rolling_averages, 'plot_rolling_averages.png')

main()

print("All of the plots and their visualizations have been generated and saved in the results directory")