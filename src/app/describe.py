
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
	try:
		import matplotlib.pyplot as plt
		import numpy as np
		
		market_cap_data = df.drop_duplicates('Ticker')['Market_Cap'].dropna()
		if len(market_cap_data) > 0:
			# Filter out infinite and negative values
			market_cap_data = market_cap_data[np.isfinite(market_cap_data) & (market_cap_data > 0)]
			if len(market_cap_data) > 0:
				plt.figure(figsize=(14, 8))
				
				# Create bar chart comparing market caps
				bars = plt.bar(range(len(market_cap_data)), market_cap_data.values, 
						     color='lightgreen', edgecolor='black', alpha=0.7)
				
				# Customize the chart
				plt.title('💰 Market Capitalization Comparison', fontsize=16, fontweight='bold')
				plt.xlabel('Stocks', fontsize=12)
				plt.ylabel('Market Cap ($)', fontsize=12)
				plt.xticks(range(len(market_cap_data)), market_cap_data.index, rotation=45, ha='right', fontsize=11)
				plt.yticks(fontsize=10)
				
				# Add value labels on bars (in billions) with better positioning
				for i, bar in enumerate(bars):
					height = bar.get_height()
					height_billions = height / 1e9
					plt.text(bar.get_x() + bar.get_width()/2., height + height*0.02,
							f'${height_billions:.1f}B', ha='center', va='bottom', fontweight='bold', fontsize=11)
				
				plt.grid(True, alpha=0.3)
				plt.tight_layout()
				plt.show(block=False)
			else:
				print("⚠️  No valid market cap data available for chart")
		else:
			print("⚠️  No market cap data available for chart")
	except Exception as e:
		print(f"❌ Error generating market cap chart: {e}")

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
	plt.show(block=False)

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
	plt.show(block=False)

def plot_pe_ratio_distribution(df):
	"""
	Plot the distribution of Price-to-Earnings (P/E) ratios across companies.
	"""
	try:
		import matplotlib.pyplot as plt
		import numpy as np
		
		pe_data = df.drop_duplicates('Ticker')['P/E'].dropna()
		if len(pe_data) > 0:
			# Filter out extreme and invalid P/E values
			pe_filtered = pe_data[np.isfinite(pe_data) & (pe_data > 0) & (pe_data < 1000)]
			if len(pe_filtered) > 0:
				plt.figure(figsize=(14, 8))
				
				# Create bar chart comparing P/E ratios
				bars = plt.bar(range(len(pe_filtered)), pe_filtered.values, 
						     color='salmon', edgecolor='black', alpha=0.7)
				
				# Customize the chart
				plt.title('📊 P/E Ratio Comparison Across Stocks', fontsize=16, fontweight='bold')
				plt.xlabel('Stocks', fontsize=12)
				plt.ylabel('P/E Ratio', fontsize=12)
				plt.xticks(range(len(pe_filtered)), pe_filtered.index, rotation=45, ha='right', fontsize=11)
				plt.yticks(fontsize=10)
				
				# Add value labels on bars with better positioning
				for i, bar in enumerate(bars):
					height = bar.get_height()
					plt.text(bar.get_x() + bar.get_width()/2., height + height*0.02,
							f'{height:.1f}', ha='center', va='bottom', fontweight='bold', fontsize=11)
				
				plt.grid(True, alpha=0.3)
				plt.tight_layout()
				plt.show(block=False)
			else:
				print("⚠️  No valid P/E data available for chart")
		else:
			print("⚠️  No P/E data available for chart")
	except Exception as e:
		print(f"❌ Error generating P/E ratio chart: {e}")

def plot_stock_data(df):
    """Generate comprehensive stock data visualizations."""
    try:
        import matplotlib.pyplot as plt
        import numpy as np
        
        # Set style
        plt.style.use('default')
        
        # Create a large figure with 6 subplots (2 rows, 3 columns)
        fig, axes = plt.subplots(2, 3, figsize=(20, 12))
        fig.suptitle('📊 Stock Data Analysis Dashboard', fontsize=18, fontweight='bold', y=0.98)
        
        # 1. Latest Prices Comparison (Top-Left)
        if 'Close' in df.columns:
            latest_prices = df.groupby('Ticker')['Close'].last().dropna()
            if len(latest_prices) > 0:
                latest_prices = latest_prices[np.isfinite(latest_prices)]
                if len(latest_prices) > 0:
                    bars = axes[0, 0].bar(range(len(latest_prices)), latest_prices.values, 
                                         color='skyblue', edgecolor='black', alpha=0.7)
                    axes[0, 0].set_title('📈 Latest Stock Prices', fontweight='bold', fontsize=12)
                    axes[0, 0].set_xlabel('Stocks', fontsize=10)
                    axes[0, 0].set_ylabel('Price ($)', fontsize=10)
                    axes[0, 0].set_xticks(range(len(latest_prices)))
                    axes[0, 0].set_xticklabels(latest_prices.index, rotation=45, ha='right', fontsize=9)
                    
                    # Add value labels with better positioning
                    for bar in bars:
                        height = bar.get_height()
                        axes[0, 0].text(bar.get_x() + bar.get_width()/2., height + height*0.02,
                                        f'${height:.2f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
                    
                    axes[0, 0].grid(True, alpha=0.3)
                else:
                    axes[0, 0].text(0.5, 0.5, 'No valid price data', ha='center', va='center', transform=axes[0, 0].transAxes)
                    axes[0, 0].set_title('📈 Latest Stock Prices')
            else:
                axes[0, 0].text(0.5, 0.5, 'No price data available', ha='center', va='center', transform=axes[0, 0].transAxes)
                axes[0, 0].set_title('📈 Latest Stock Prices')
        
        # 2. Sector Distribution (Top-Middle)
        if 'Sector' in df.columns:
            sector_counts = df.drop_duplicates('Ticker')['Sector'].dropna().value_counts()
            if len(sector_counts) > 0:
                axes[0, 1].pie(sector_counts.values, labels=sector_counts.index, autopct='%1.1f%%', startangle=90)
                axes[0, 1].set_title('🏢 Sector Distribution', fontweight='bold', fontsize=12)
            else:
                axes[0, 1].text(0.5, 0.5, 'No sector data available', ha='center', va='center', transform=axes[0, 1].transAxes)
                axes[0, 1].set_title('🏢 Sector Distribution')
        
        # 3. Market Cap Comparison (Top-Right)
        if 'Market_Cap' in df.columns:
            market_cap_data = df.drop_duplicates('Ticker')['Market_Cap'].dropna()
            if len(market_cap_data) > 0:
                market_cap_data = market_cap_data[np.isfinite(market_cap_data) & (market_cap_data > 0)]
                if len(market_cap_data) > 0:
                    bars = axes[0, 2].bar(range(len(market_cap_data)), market_cap_data.values, 
                                         color='lightgreen', edgecolor='black', alpha=0.7)
                    axes[0, 2].set_title('💰 Market Capitalization', fontweight='bold', fontsize=12)
                    axes[0, 2].set_xlabel('Stocks', fontsize=10)
                    axes[0, 2].set_ylabel('Market Cap ($)', fontsize=10)
                    axes[0, 2].set_xticks(range(len(market_cap_data)))
                    axes[0, 2].set_xticklabels(market_cap_data.index, rotation=45, ha='right', fontsize=9)
                    
                    # Add value labels in billions
                    for bar in bars:
                        height = bar.get_height()
                        height_billions = height / 1e9
                        axes[0, 2].text(bar.get_x() + bar.get_width()/2., height + height*0.02,
                                        f'${height_billions:.1f}B', ha='center', va='bottom', fontsize=9, fontweight='bold')
                    
                    axes[0, 2].grid(True, alpha=0.3)
                else:
                    axes[0, 2].text(0.5, 0.5, 'No valid market cap data', ha='center', va='center', transform=axes[0, 2].transAxes)
                    axes[0, 2].set_title('💰 Market Capitalization')
            else:
                axes[0, 2].text(0.5, 0.5, 'No market cap data available', ha='center', va='center', transform=axes[0, 2].transAxes)
                axes[0, 2].set_title('💰 Market Capitalization')
        
        # 4. P/E Ratio Comparison (Bottom-Left)
        if 'P/E' in df.columns:
            pe_data = df.drop_duplicates('Ticker')['P/E'].dropna()
            if len(pe_data) > 0:
                pe_filtered = pe_data[np.isfinite(pe_data) & (pe_data > 0) & (pe_data < 1000)]
                if len(pe_filtered) > 0:
                    bars = axes[1, 0].bar(range(len(pe_filtered)), pe_filtered.values, 
                                         color='salmon', edgecolor='black', alpha=0.7)
                    axes[1, 0].set_title('📊 P/E Ratio Comparison', fontweight='bold', fontsize=12)
                    axes[1, 0].set_xlabel('Stocks', fontsize=10)
                    axes[1, 0].set_ylabel('P/E Ratio', fontsize=10)
                    axes[1, 0].set_xticks(range(len(pe_filtered)))
                    axes[1, 0].set_xticklabels(pe_filtered.index, rotation=45, ha='right', fontsize=9)
                    
                    # Add value labels
                    for bar in bars:
                        height = bar.get_height()
                        axes[1, 0].text(bar.get_x() + bar.get_width()/2., height + height*0.02,
                                        f'{height:.1f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
                    
                    axes[1, 0].grid(True, alpha=0.3)
                else:
                    axes[1, 0].text(0.5, 0.5, 'No valid P/E data', ha='center', va='center', transform=axes[1, 0].transAxes)
                    axes[1, 0].set_title('📊 P/E Ratio Comparison')
            else:
                axes[1, 0].text(0.5, 0.5, 'No P/E data available', ha='center', va='center', transform=axes[1, 0].transAxes)
                axes[1, 0].set_title('📊 P/E Ratio Comparison')
        
        # 5. RSI Comparison (Bottom-Middle)
        if 'RSI_14' in df.columns:
            latest_rsi = df.groupby('Ticker')['RSI_14'].last().dropna()
            if len(latest_rsi) > 0:
                latest_rsi = latest_rsi[np.isfinite(latest_rsi)]
                if len(latest_rsi) > 0:
                    bars = axes[1, 1].bar(range(len(latest_rsi)), latest_rsi.values, 
                                         color='purple', edgecolor='black', alpha=0.7)
                    axes[1, 1].set_title('📊 Latest RSI Values', fontweight='bold', fontsize=12)
                    axes[1, 1].set_xlabel('Stocks', fontsize=10)
                    axes[1, 1].set_ylabel('RSI Value', fontsize=10)
                    axes[1, 1].set_xticks(range(len(latest_rsi)))
                    axes[1, 1].set_xticklabels(latest_rsi.index, rotation=45, ha='right', fontsize=9)
                    
                    # Add value labels
                    for bar in bars:
                        height = bar.get_height()
                        axes[1, 1].text(bar.get_x() + bar.get_width()/2., height + height*0.02,
                                        f'{height:.1f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
                    
                    # Add overbought/oversold lines
                    axes[1, 1].axhline(y=70, color='red', linestyle='--', alpha=0.7, label='Overbought (70)')
                    axes[1, 1].axhline(y=30, color='green', linestyle='--', alpha=0.7, label='Oversold (30)')
                    axes[1, 1].legend(fontsize=8)
                    
                    axes[1, 1].grid(True, alpha=0.3)
                else:
                    axes[1, 1].text(0.5, 0.5, 'No valid RSI data', ha='center', va='center', transform=axes[1, 1].transAxes)
                    axes[1, 1].set_title('📊 Latest RSI Values')
            else:
                axes[1, 1].text(0.5, 0.5, 'No RSI data available', ha='center', va='center', transform=axes[1, 1].transAxes)
                axes[1, 1].set_title('📊 Latest RSI Values')
        
        # 6. Moving Averages Comparison (Bottom-Right)
        if 'Close' in df.columns and 'MA20' in df.columns:
            latest_data = df.groupby('Ticker').agg({
                'Close': 'last',
                'MA20': 'last',
                'MA200': 'last'
            }).dropna()
            
            if len(latest_data) > 0:
                latest_data = latest_data[np.isfinite(latest_data).all(axis=1)]
                if len(latest_data) > 0:
                    x = np.arange(len(latest_data))
                    width = 0.25
                    
                    bars1 = axes[1, 2].bar(x - width, latest_data['Close'], width, label='Close Price', 
                                           color='blue', alpha=0.7, edgecolor='black')
                    bars2 = axes[1, 2].bar(x, latest_data['MA20'], width, label='MA20', 
                                           color='red', alpha=0.7, edgecolor='black')
                    bars3 = axes[1, 2].bar(x + width, latest_data['MA200'], width, label='MA200', 
                                           color='orange', alpha=0.7, edgecolor='black')
                    
                    axes[1, 2].set_title('📈 Price & Moving Averages', fontweight='bold', fontsize=12)
                    axes[1, 2].set_xlabel('Stocks', fontsize=10)
                    axes[1, 2].set_ylabel('Price ($)', fontsize=10)
                    axes[1, 2].set_xticks(x)
                    axes[1, 2].set_xticklabels(latest_data.index, rotation=45, ha='right', fontsize=9)
                    axes[1, 2].legend(fontsize=8)
                    
                    # Add value labels (only for Close Price to avoid clutter)
                    for bar in bars1:
                        height = bar.get_height()
                        if np.isfinite(height):
                            axes[1, 2].text(bar.get_x() + bar.get_width()/2., height + height*0.02,
                                            f'${height:.0f}', ha='center', va='bottom', fontsize=7)
                    
                    axes[1, 2].grid(True, alpha=0.3)
                else:
                    axes[1, 2].text(0.5, 0.5, 'No valid MA data', ha='center', va='center', transform=axes[1, 2].transAxes)
                    axes[1, 2].set_title('📈 Price & Moving Averages')
            else:
                axes[1, 2].text(0.5, 0.5, 'No MA data available', ha='center', va='center', transform=axes[1, 2].transAxes)
                axes[1, 2].set_title('📈 Price & Moving Averages')
        
        # Adjust layout and display
        plt.tight_layout()
        plt.show(block=False)
        
    except ImportError:
        print("❌ Matplotlib/Seaborn not available. Install with: pip install matplotlib seaborn")
    except Exception as e:
        print(f"❌ Error generating charts: {e}")
        print(f"   └─ This might be due to missing or invalid data")

def plot_rsi_analysis(df):
    """Generate RSI analysis charts."""
    try:
        import matplotlib.pyplot as plt
        import numpy as np
        
        # Get latest RSI for each stock
        latest_rsi = df.groupby('Ticker')['RSI_14'].last().dropna()
        if len(latest_rsi) > 0:
            # Filter out infinite values
            latest_rsi = latest_rsi[np.isfinite(latest_rsi)]
            if len(latest_rsi) > 0:
                plt.figure(figsize=(14, 8))
                
                # Create bar chart comparing RSI values
                bars = plt.bar(range(len(latest_rsi)), latest_rsi.values, 
                             color='purple', edgecolor='black', alpha=0.7)
                
                # Customize the chart
                plt.title('📊 Latest RSI Values Comparison', fontsize=16, fontweight='bold')
                plt.xlabel('Stocks', fontsize=12)
                plt.ylabel('RSI Value', fontsize=12)
                plt.xticks(range(len(latest_rsi)), latest_rsi.index, rotation=45, ha='right', fontsize=11)
                plt.yticks(fontsize=10)
                
                # Add value labels on bars with better positioning
                for i, bar in enumerate(bars):
                    height = bar.get_height()
                    plt.text(bar.get_x() + bar.get_width()/2., height + height*0.02,
                            f'{height:.1f}', ha='center', va='bottom', fontweight='bold', fontsize=11)
                
                # Add overbought/oversold lines
                plt.axhline(y=70, color='red', linestyle='--', alpha=0.7, label='Overbought (70)')
                plt.axhline(y=30, color='green', linestyle='--', alpha=0.7, label='Oversold (30)')
                plt.legend(fontsize=10)
                
                plt.grid(True, alpha=0.3)
                plt.tight_layout()
                plt.show(block=False)
            else:
                print("⚠️  No valid RSI data available for chart")
        else:
            print("⚠️  No RSI data available for chart")
        
    except Exception as e:
        print(f"❌ Error generating RSI charts: {e}")

def plot_moving_averages(df):
    """Generate moving average analysis charts."""
    try:
        import matplotlib.pyplot as plt
        import numpy as np
        
        # Get latest prices and moving averages for each stock
        latest_data = df.groupby('Ticker').agg({
            'Close': 'last',
            'MA20': 'last',
            'MA200': 'last'
        }).dropna()
        
        if len(latest_data) > 0:
            # Filter out infinite values
            latest_data = latest_data[np.isfinite(latest_data).all(axis=1)]
            if len(latest_data) > 0:
                plt.figure(figsize=(16, 9))
                
                # Create grouped bar chart
                x = np.arange(len(latest_data))
                width = 0.25
                
                bars1 = plt.bar(x - width, latest_data['Close'], width, label='Close Price', 
                               color='blue', alpha=0.7, edgecolor='black')
                bars2 = plt.bar(x, latest_data['MA20'], width, label='MA20', 
                               color='red', alpha=0.7, edgecolor='black')
                bars3 = plt.bar(x + width, latest_data['MA200'], width, label='MA200', 
                               color='orange', alpha=0.7, edgecolor='black')
                
                # Customize the chart
                plt.title('📈 Latest Price & Moving Averages Comparison', fontsize=16, fontweight='bold')
                plt.xlabel('Stocks', fontsize=12)
                plt.ylabel('Price ($)', fontsize=12)
                plt.xticks(x, latest_data.index, rotation=45, ha='right', fontsize=11)
                plt.yticks(fontsize=10)
                plt.legend(fontsize=10)
                
                # Add value labels on bars (only for Close Price to avoid clutter)
                for bar in bars1:
                    height = bar.get_height()
                    if np.isfinite(height):
                        plt.text(bar.get_x() + bar.get_width()/2., height + height*0.02,
                                f'${height:.0f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
                
                plt.grid(True, alpha=0.3)
                plt.tight_layout()
                plt.show(block=False)
            else:
                print("⚠️  No valid moving average data available for chart")
        else:
            print("⚠️  No moving average data available for chart")
        
    except Exception as e:
        print(f"❌ Error generating MA charts: {e}")

def plot_price_distribution(df):
    """Plot the distribution of stock prices."""
    try:
        import matplotlib.pyplot as plt
        import numpy as np
        
        # Get latest price for each stock
        latest_prices = df.groupby('Ticker')['Close'].last().dropna()
        if len(latest_prices) > 0:
            # Filter out infinite values
            latest_prices = latest_prices[np.isfinite(latest_prices)]
            if len(latest_prices) > 0:
                plt.figure(figsize=(14, 8))
                
                # Create bar chart comparing prices
                bars = plt.bar(range(len(latest_prices)), latest_prices.values, 
                             color='skyblue', edgecolor='black', alpha=0.7)
                
                # Customize the chart
                plt.title('📈 Latest Stock Prices Comparison', fontsize=16, fontweight='bold')
                plt.xlabel('Stocks', fontsize=12)
                plt.ylabel('Price ($)', fontsize=12)
                plt.xticks(range(len(latest_prices)), latest_prices.index, rotation=45, ha='right', fontsize=11)
                plt.yticks(fontsize=10)
                
                # Add value labels on bars with better positioning
                for i, bar in enumerate(bars):
                    height = bar.get_height()
                    plt.text(bar.get_x() + bar.get_width()/2., height + height*0.02,
                            f'${height:.2f}', ha='center', va='bottom', fontweight='bold', fontsize=11)
                
                plt.grid(True, alpha=0.3)
                plt.tight_layout()
                plt.show(block=False)
            else:
                print("⚠️  No valid price data available for chart")
        else:
            print("⚠️  No price data available for chart")
        
    except Exception as e:
        print(f"❌ Error generating price distribution chart: {e}")

def plot_sector_distribution(df):
    """Plot the distribution of stocks across sectors."""
    try:
        import matplotlib.pyplot as plt
        
        sector_counts = df.drop_duplicates('Ticker')['Sector'].dropna().value_counts()
        
        if len(sector_counts) > 0:
            plt.figure(figsize=(14, 8))
            
            # Create bar chart
            bars = plt.bar(range(len(sector_counts)), sector_counts.values, 
                         color='lightcoral', edgecolor='black', alpha=0.7)
            
            # Customize the chart
            plt.title('🏢 Sector Distribution of Selected Stocks', fontsize=16, fontweight='bold')
            plt.xlabel('Sector', fontsize=12)
            plt.ylabel('Number of Stocks', fontsize=12)
            plt.xticks(range(len(sector_counts)), sector_counts.index, rotation=45, ha='right', fontsize=11)
            plt.yticks(fontsize=10)
            
            # Add value labels on bars with better positioning
            for i, bar in enumerate(bars):
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height + height*0.02,
                        str(int(height)), ha='center', va='bottom', fontweight='bold', fontsize=11)
            
            plt.grid(True, alpha=0.3)
            plt.tight_layout()
            plt.show(block=False)
        else:
            print("⚠️  No sector data available for chart")
        
    except Exception as e:
        print(f"❌ Error generating sector distribution chart: {e}")