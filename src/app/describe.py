
# Statistics, small plots, and facts extraction
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def show_basic_stats(df):
	"""
	Print basic statistics and info for the DataFrame.
	"""
	print("\n--- DataFrame Info ---")
	print(df.info())
	print("\n--- First 5 Rows ---")
	print(df.head())
	print("\n--- Basic Statistics ---")
	print(df.describe(include='all'))
	print("\n--- Missing Values per Column ---")
	print(df.isnull().sum())

def plot_market_cap_distribution(df):
	"""
	Plot the distribution of Market Capitalization across companies.
	"""
	plt.figure(figsize=(10,4))
	sns.histplot(df.drop_duplicates('Ticker')['Market_Cap']/1e9, bins=30, kde=True)
	plt.title('Distribution of Market Capitalization (in Billions USD)')
	plt.xlabel('Market Cap (Billions USD)')
	plt.ylabel('Count')
	plt.grid(True)
	plt.show()

def plot_rsi_over_time(df, ticker):
	"""
	Plot the RSI (Relative Strength Index) over time for a given ticker.
	"""
	ticker_df = df[df['Ticker'] == ticker]
	plt.figure(figsize=(10,4))
	sns.lineplot(data=ticker_df, x='Date', y='RSI_14')
	plt.title(f'{ticker} RSI (14 Days) Over Time')
	plt.axhline(70, color='red', linestyle='--')  # Overbought line
	plt.axhline(30, color='green', linestyle='--')  # Oversold line
	plt.xlabel('Date')
	plt.ylabel('RSI Value')
	plt.grid(True)
	plt.show()

def plot_close_with_ma(df, ticker):
	"""
	Plot Close Price with MA20 and MA200 for a given ticker.
	"""
	ticker_df = df[df['Ticker'] == ticker]
	plt.figure(figsize=(10,4))
	plt.plot(ticker_df['Date'], ticker_df['Close'], label='Close Price')
	plt.plot(ticker_df['Date'], ticker_df['MA20'], label='MA20')
	plt.plot(ticker_df['Date'], ticker_df['MA200'], label='MA200')
	plt.title(f'{ticker} Close Price with MA20 and MA200')
	plt.xlabel('Date')
	plt.ylabel('Price (USD)')
	plt.legend()
	plt.grid(True)
	plt.show()

def plot_pe_ratio_distribution(df):
	"""
	Plot the distribution of Price-to-Earnings (P/E) ratios across companies.
	"""
	plt.figure(figsize=(10,4))
	sns.histplot(df.drop_duplicates('Ticker')['P/E'], bins=30, kde=True)
	plt.title('Distribution of P/E Ratios Across Companies')
	plt.xlabel('P/E Ratio')
	plt.ylabel('Count')
	plt.grid(True)
	plt.show()

def plot_stock_data(df):
    """Generate comprehensive stock data visualizations."""
    try:
        import matplotlib.pyplot as plt
        import seaborn as sns
        
        # Set style
        plt.style.use('default')
        sns.set_palette("husl")
        
        # Create subplots
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('📊 Stock Data Analysis Dashboard', fontsize=16, fontweight='bold')
        
        # 1. Price Distribution
        if 'Close' in df.columns:
            axes[0, 0].hist(df['Close'].dropna(), bins=30, alpha=0.7, color='skyblue', edgecolor='black')
            axes[0, 0].set_title('📈 Price Distribution')
            axes[0, 0].set_xlabel('Close Price ($)')
            axes[0, 0].set_ylabel('Frequency')
            axes[0, 0].grid(True, alpha=0.3)
        
        # 2. Sector Distribution
        if 'Sector' in df.columns:
            sector_counts = df.drop_duplicates('Ticker')['Sector'].value_counts()
            axes[0, 1].pie(sector_counts.values, labels=sector_counts.index, autopct='%1.1f%%', startangle=90)
            axes[0, 1].set_title('🏢 Sector Distribution')
        
        # 3. Market Cap Distribution
        if 'Market_Cap' in df.columns:
            market_cap_data = df.drop_duplicates('Ticker')['Market_Cap'].dropna()
            if len(market_cap_data) > 0:
                axes[1, 0].hist(market_cap_data, bins=20, alpha=0.7, color='lightgreen', edgecolor='black')
                axes[1, 0].set_title('💰 Market Cap Distribution')
                axes[1, 0].set_xlabel('Market Cap ($)')
                axes[1, 0].set_ylabel('Frequency')
                axes[1, 0].grid(True, alpha=0.3)
        
        # 4. P/E Ratio Distribution
        if 'P/E' in df.columns:
            pe_data = df.drop_duplicates('Ticker')['P/E'].dropna()
            if len(pe_data) > 0:
                # Filter out extreme P/E values for better visualization
                pe_filtered = pe_data[(pe_data > 0) & (pe_data < 100)]
                if len(pe_filtered) > 0:
                    axes[1, 1].hist(pe_filtered, bins=20, alpha=0.7, color='salmon', edgecolor='black')
                    axes[1, 1].set_title('📊 P/E Ratio Distribution')
                    axes[1, 1].set_xlabel('P/E Ratio')
                    axes[1, 1].set_ylabel('Frequency')
                    axes[1, 1].grid(True, alpha=0.3)
        
        # Adjust layout and display
        plt.tight_layout()
        plt.show()
        
        # Additional specialized plots if data available
        if 'RSI_14' in df.columns and 'Ticker' in df.columns:
            plot_rsi_analysis(df)
            
        if 'Close' in df.columns and 'MA20' in df.columns:
            plot_moving_averages(df)
            
    except ImportError:
        print("❌ Matplotlib/Seaborn not available. Install with: pip install matplotlib seaborn")
    except Exception as e:
        print(f"❌ Error generating charts: {e}")

def plot_rsi_analysis(df):
    """Generate RSI analysis charts."""
    try:
        import matplotlib.pyplot as plt
        
        # Get unique tickers
        tickers = df['Ticker'].unique()[:5]  # Limit to first 5 for readability
        
        fig, axes = plt.subplots(len(tickers), 1, figsize=(12, 3*len(tickers)))
        if len(tickers) == 1:
            axes = [axes]
        
        fig.suptitle('📊 RSI Analysis by Stock', fontsize=14, fontweight='bold')
        
        for i, ticker in enumerate(tickers):
            ticker_data = df[df['Ticker'] == ticker].sort_values('Date')
            
            if 'RSI_14' in ticker_data.columns and 'Date' in ticker_data.columns:
                axes[i].plot(ticker_data['Date'], ticker_data['RSI_14'], linewidth=2, color='purple')
                axes[i].axhline(y=70, color='red', linestyle='--', alpha=0.7, label='Overbought (70)')
                axes[i].axhline(y=30, color='green', linestyle='--', alpha=0.7, label='Oversold (30)')
                axes[i].set_title(f'{ticker} - RSI 14')
                axes[i].set_ylabel('RSI')
                axes[i].grid(True, alpha=0.3)
                axes[i].legend()
                
                # Rotate x-axis labels for better readability
                axes[i].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.show()
        
    except Exception as e:
        print(f"❌ Error generating RSI charts: {e}")

def plot_moving_averages(df):
    """Generate moving average analysis charts."""
    try:
        import matplotlib.pyplot as plt
        
        # Get unique tickers
        tickers = df['Ticker'].unique()[:3]  # Limit to first 3 for readability
        
        fig, axes = plt.subplots(len(tickers), 1, figsize=(12, 4*len(tickers)))
        if len(tickers) == 1:
            axes = [axes]
        
        fig.suptitle('📈 Moving Averages Analysis', fontsize=14, fontweight='bold')
        
        for i, ticker in enumerate(tickers):
            ticker_data = df[df['Ticker'] == ticker].sort_values('Date')
            
            if 'Close' in ticker_data.columns and 'Date' in ticker_data.columns:
                axes[i].plot(ticker_data['Date'], ticker_data['Close'], linewidth=2, color='blue', label='Close Price')
                
                if 'MA20' in ticker_data.columns:
                    axes[i].plot(ticker_data['Date'], ticker_data['MA20'], linewidth=2, color='red', label='MA20', alpha=0.8)
                
                if 'MA200' in ticker_data.columns:
                    axes[i].plot(ticker_data['Date'], ticker_data['MA200'], linewidth=2, color='orange', label='MA200', alpha=0.8)
                
                axes[i].set_title(f'{ticker} - Price & Moving Averages')
                axes[i].set_ylabel('Price ($)')
                axes[i].grid(True, alpha=0.3)
                axes[i].legend()
                
                # Rotate x-axis labels for better readability
                axes[i].tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        plt.show()
        
    except Exception as e:
        print(f"❌ Error generating MA charts: {e}")