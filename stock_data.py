# Task 1: Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Task 2: Load dataset

df=pd.read_csv("all_stocks_5yr.csv")
print(df.head())
print()
print(df.shape)
print()
print(df.info())

# •	How many rows and columns are present?
print("\nRows and Columns:",df.count())
print("Row, column :",df.shape)


# •	What are the column names?
print("column:",list(df.columns))

# •	Which columns contain numerical values?
numeric_columns = df.select_dtypes(include=['number']).columns
print("Numerical Columns:")
print(numeric_columns.tolist())



# Task 3: Data cleaning
# python
# Check missing values
print(df.isnull().sum())


# # Check duplicates
print(df.duplicated().sum())

# # Remove duplicates
df.drop_duplicates(inplace=True)

# # Convert Date into datetime
df['date'] = pd.to_datetime(df['date'])
print("\n convert date into datetime:",df['date'])

# # Sort by date
df = df.sort_values('date')
print(df.isnull().sum())

# Task 4: Statistical analysis using Pandas and NumPy
# python
# Statistical summary
print(df.describe())

# Average closing price
print(df['close'].mean())

# Maximum closing price
print(df['close'].max())

# Minimum closing price
print(df['close'].min())

# Standard deviation
print(df['close'].std())



# 1.	What is the average closing price?
average_closing_price=df["close"].mean()
print("Average of closing price:",average_closing_price)



# 2.	Which date had the highest closing price?
highest_closing=df["close"].max()
print("Highest closing price:",highest_closing)


# 3.	Which date had the lowest closing price?
lowest_closing=df["close"].min()
print("Highest closing price:",lowest_closing)


# 4.	What is the average daily return?

df['Daily_Return'] = df['close'].pct_change() * 100

print(df[['date', 'close', 'Daily_Return']].head())



# 5.	What is the highest daily return?\
df['Highest_Daily_Return'] = df['close'].max()

print(df[['date', 'close', 'Highest_Daily_Return']].head())

# 6.	What is the lowest daily return?
df["Lowest_daily_return"]=df[["close"].min()]
print(df[['date','close','Lowest_daily_return']].head())

# 7.	How does trading volume change over time?

# 8.	What is the relationship between stock price and volume?
# 9.	How do 20-day and 50-day moving averages compare?
# 10.	Which stock performed better if you analyze multiple companies?



# Task 5: Calculate daily returns
# python
df['Daily_Return'] = df['close'].pct_change() * 100

print(df[['date', 'close', 'Daily_Return']].head())


# Task 6: Calculate moving averages
# python
df['MA_20'] = df['close'].rolling(window=20).mean()

df['MA_50'] = df['close'].rolling(window=50).mean()

print(df[['date', 'close', 'MA_20', 'MA_50']].tail())


# Task 7: Visualize stock prices using Matplotlib
# python
plt.figure(figsize=(12,6))

plt.plot(df['date'], df['close'], label='Closing Price')

plt.title('Stock Market Closing Price')
plt.xlabel('Date')
plt.ylabel('Stock Price')

plt.legend()
plt.show()


# Task 8: Moving average visualization
# python
plt.figure(figsize=(12,6))

plt.plot(df['date'], df['close'], label='Close Price')
plt.plot(df['date'], df['MA_20'], label='20 Day MA')
plt.plot(df['date'], df['MA_50'], label='50 Day MA')

plt.title('Stock Price Moving Average Analysis')
plt.xlabel('Date')
plt.ylabel('Price')

plt.legend()
plt.show()


# Task 9: Daily return distribution using Seaborn
# python
plt.figure(figsize=(10,5))

sns.histplot(
    df['Daily_Return'].dropna(),
    bins=50,
    kde=True
)

plt.title('Daily Stock Returns Distribution')
plt.show()


# Task 10: Correlation analysis
# python
correlation = df[
    ['open', 'high', 'low', 'close', 'volume']
].corr()

plt.figure(figsize=(8,6))

sns.heatmap(
    correlation,
    annot=True,
    cmap='coolwarm'
)

plt.title('Stock Market Correlation')
plt.show()


df.to_csv("Stock Cleaned.csv",index=True)
print("Save Stock Cleaned.csv")




