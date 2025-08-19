import requests
import pandas as pd
import os
from datetime import datetime, timedelta
import json
import time
from dotenv import load_dotenv

# ------------- STEP 1: Define all available stocks with metadata -------------
STOCKS_METADATA = {
    'AAPL': {'name': 'Apple Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'MSFT': {'name': 'Microsoft Corporation', 'sector': 'Technology', 'market_cap': 'Large'},
    'GOOG': {'name': 'Alphabet Inc.', 'sector': 'Communication Services', 'market_cap': 'Large'},
    'AMZN': {'name': 'Amazon.com Inc.', 'sector': 'Consumer Discretionary', 'market_cap': 'Large'},
    'META': {'name': 'Meta Platforms Inc.', 'sector': 'Communication Services', 'market_cap': 'Large'},
    'TSLA': {'name': 'Tesla Inc.', 'sector': 'Consumer Discretionary', 'market_cap': 'Large'},
    'NVDA': {'name': 'NVIDIA Corporation', 'sector': 'Technology', 'market_cap': 'Large'},
    'BRK-B': {'name': 'Berkshire Hathaway Inc.', 'sector': 'Financials', 'market_cap': 'Large'},
    'V': {'name': 'Visa Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'JPM': {'name': 'JPMorgan Chase & Co.', 'sector': 'Financials', 'market_cap': 'Large'},
    'JNJ': {'name': 'Johnson & Johnson', 'sector': 'Health Care', 'market_cap': 'Large'},
    'UNH': {'name': 'UnitedHealth Group Inc.', 'sector': 'Health Care', 'market_cap': 'Large'},
    'XOM': {'name': 'Exxon Mobil Corporation', 'sector': 'Energy', 'market_cap': 'Large'},
    'PG': {'name': 'Procter & Gamble Co.', 'sector': 'Consumer Staples', 'market_cap': 'Large'},
    'MA': {'name': 'Mastercard Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'HD': {'name': 'Home Depot Inc.', 'sector': 'Consumer Discretionary', 'market_cap': 'Large'},
    'CVX': {'name': 'Chevron Corporation', 'sector': 'Energy', 'market_cap': 'Large'},
    'ABBV': {'name': 'AbbVie Inc.', 'sector': 'Health Care', 'market_cap': 'Large'},
    'LLY': {'name': 'Eli Lilly and Company', 'sector': 'Health Care', 'market_cap': 'Large'},
    'MRK': {'name': 'Merck & Co. Inc.', 'sector': 'Health Care', 'market_cap': 'Large'},
    'AVGO': {'name': 'Broadcom Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'PEP': {'name': 'PepsiCo Inc.', 'sector': 'Consumer Staples', 'market_cap': 'Large'},
    'KO': {'name': 'Coca-Cola Company', 'sector': 'Consumer Staples', 'market_cap': 'Large'},
    'COST': {'name': 'Costco Wholesale Corporation', 'sector': 'Consumer Staples', 'market_cap': 'Large'},
    'PFE': {'name': 'Pfizer Inc.', 'sector': 'Health Care', 'market_cap': 'Large'},
    'ADBE': {'name': 'Adobe Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'TMO': {'name': 'Thermo Fisher Scientific Inc.', 'sector': 'Health Care', 'market_cap': 'Large'},
    'WMT': {'name': 'Walmart Inc.', 'sector': 'Consumer Staples', 'market_cap': 'Large'},
    'CSCO': {'name': 'Cisco Systems Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'BAC': {'name': 'Bank of America Corp.', 'sector': 'Financials', 'market_cap': 'Large'},
    'ORCL': {'name': 'Oracle Corporation', 'sector': 'Technology', 'market_cap': 'Large'},
    'MCD': {'name': "McDonald's Corporation", 'sector': 'Consumer Discretionary', 'market_cap': 'Large'},
    'AMD': {'name': 'Advanced Micro Devices Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'ABT': {'name': 'Abbott Laboratories', 'sector': 'Health Care', 'market_cap': 'Large'},
    'CRM': {'name': 'Salesforce Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'DIS': {'name': 'Walt Disney Company', 'sector': 'Communication Services', 'market_cap': 'Large'},
    'NFLX': {'name': 'Netflix Inc.', 'sector': 'Communication Services', 'market_cap': 'Large'},
    'NKE': {'name': 'NIKE Inc.', 'sector': 'Consumer Discretionary', 'market_cap': 'Large'},
    'INTC': {'name': 'Intel Corporation', 'sector': 'Technology', 'market_cap': 'Large'},
    'VZ': {'name': 'Verizon Communications Inc.', 'sector': 'Communication Services', 'market_cap': 'Large'},
    'LIN': {'name': 'Linde plc', 'sector': 'Materials', 'market_cap': 'Large'},
    'WFC': {'name': 'Wells Fargo & Company', 'sector': 'Financials', 'market_cap': 'Large'},
    'ACN': {'name': 'Accenture plc', 'sector': 'Technology', 'market_cap': 'Large'},
    'DHR': {'name': 'Danaher Corporation', 'sector': 'Health Care', 'market_cap': 'Large'},
    'TXN': {'name': 'Texas Instruments Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'QCOM': {'name': 'QUALCOMM Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'AMGN': {'name': 'Amgen Inc.', 'sector': 'Health Care', 'market_cap': 'Large'},
    'MDT': {'name': 'Medtronic plc', 'sector': 'Health Care', 'market_cap': 'Large'},
    'NEE': {'name': 'NextEra Energy Inc.', 'sector': 'Utilities', 'market_cap': 'Large'},
    'PM': {'name': 'Philip Morris International Inc.', 'sector': 'Consumer Staples', 'market_cap': 'Large'},
    'UPS': {'name': 'United Parcel Service Inc.', 'sector': 'Industrials', 'market_cap': 'Large'},
    'BMY': {'name': 'Bristol-Myers Squibb Company', 'sector': 'Health Care', 'market_cap': 'Large'},
    'MS': {'name': 'Morgan Stanley', 'sector': 'Financials', 'market_cap': 'Large'},
    'RTX': {'name': 'Raytheon Technologies Corporation', 'sector': 'Industrials', 'market_cap': 'Large'},
    'UNP': {'name': 'Union Pacific Corporation', 'sector': 'Industrials', 'market_cap': 'Large'},
    'LOW': {'name': "Lowe's Companies Inc.", 'sector': 'Consumer Discretionary', 'market_cap': 'Large'},
    'SPGI': {'name': "S&P Global Inc.", 'sector': 'Financials', 'market_cap': 'Large'},
    'PLD': {'name': 'Prologis Inc.', 'sector': 'Real Estate', 'market_cap': 'Large'},
    'IBM': {'name': 'International Business Machines Corporation', 'sector': 'Technology', 'market_cap': 'Large'},
    'GS': {'name': 'Goldman Sachs Group Inc.', 'sector': 'Financials', 'market_cap': 'Large'},
    'INTU': {'name': 'Intuit Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'SBUX': {'name': 'Starbucks Corporation', 'sector': 'Consumer Discretionary', 'market_cap': 'Large'},
    'ISRG': {'name': 'Intuitive Surgical Inc.', 'sector': 'Health Care', 'market_cap': 'Large'},
    'AXP': {'name': 'American Express Company', 'sector': 'Financials', 'market_cap': 'Large'},
    'T': {'name': 'AT&T Inc.', 'sector': 'Communication Services', 'market_cap': 'Large'},
    'CAT': {'name': 'Caterpillar Inc.', 'sector': 'Industrials', 'market_cap': 'Large'},
    'DE': {'name': 'Deere & Company', 'sector': 'Industrials', 'market_cap': 'Large'},
    'BLK': {'name': 'BlackRock Inc.', 'sector': 'Financials', 'market_cap': 'Large'},
    'GE': {'name': 'General Electric Company', 'sector': 'Industrials', 'market_cap': 'Large'},
    'SYK': {'name': 'Stryker Corporation', 'sector': 'Health Care', 'market_cap': 'Large'},
    'NOW': {'name': 'ServiceNow Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'AMAT': {'name': 'Applied Materials Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'ELV': {'name': 'Elevance Health Inc.', 'sector': 'Health Care', 'market_cap': 'Large'},
    'CI': {'name': 'Cigna Corporation', 'sector': 'Health Care', 'market_cap': 'Large'},
    'ZTS': {'name': 'Zoetis Inc.', 'sector': 'Health Care', 'market_cap': 'Large'},
    'CB': {'name': 'Chubb Limited', 'sector': 'Financials', 'market_cap': 'Large'},
    'SCHW': {'name': 'Charles Schwab Corporation', 'sector': 'Financials', 'market_cap': 'Large'},
    'ADI': {'name': 'Analog Devices Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'MDLZ': {'name': 'Mondelez International Inc.', 'sector': 'Consumer Staples', 'market_cap': 'Large'},
    'MMC': {'name': 'Marsh & McLennan Companies Inc.', 'sector': 'Financials', 'market_cap': 'Large'},
    'LRCX': {'name': 'Lam Research Corporation', 'sector': 'Technology', 'market_cap': 'Large'},
    'GILD': {'name': 'Gilead Sciences Inc.', 'sector': 'Health Care', 'market_cap': 'Large'},
    'MO': {'name': 'Altria Group Inc.', 'sector': 'Consumer Staples', 'market_cap': 'Large'},
    'PGR': {'name': 'Progressive Corporation', 'sector': 'Financials', 'market_cap': 'Large'},
    'BKNG': {'name': 'Booking Holdings Inc.', 'sector': 'Consumer Discretionary', 'market_cap': 'Large'},
    'ADP': {'name': 'Automatic Data Processing Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'LMT': {'name': 'Lockheed Martin Corporation', 'sector': 'Industrials', 'market_cap': 'Large'},
    'TGT': {'name': 'Target Corporation', 'sector': 'Consumer Discretionary', 'market_cap': 'Large'},
    'BA': {'name': 'Boeing Company', 'sector': 'Industrials', 'market_cap': 'Large'},
    'USB': {'name': 'U.S. Bancorp', 'sector': 'Financials', 'market_cap': 'Large'},
    'SO': {'name': 'Southern Company', 'sector': 'Utilities', 'market_cap': 'Large'},
    'C': {'name': 'Citigroup Inc.', 'sector': 'Financials', 'market_cap': 'Large'},
    'VRTX': {'name': 'Vertex Pharmaceuticals Inc.', 'sector': 'Health Care', 'market_cap': 'Large'},
    'GM': {'name': 'General Motors Company', 'sector': 'Consumer Discretionary', 'market_cap': 'Large'},
    'BDX': {'name': 'Becton Dickinson and Company', 'sector': 'Health Care', 'market_cap': 'Large'},
    'FDX': {'name': 'FedEx Corporation', 'sector': 'Industrials', 'market_cap': 'Large'},
    'MU': {'name': 'Micron Technology Inc.', 'sector': 'Technology', 'market_cap': 'Large'},
    'CL': {'name': 'Colgate-Palmolive Company', 'sector': 'Consumer Staples', 'market_cap': 'Large'},
    'APD': {'name': 'Air Products and Chemicals Inc.', 'sector': 'Materials', 'market_cap': 'Large'},
    'TMUS': {'name': 'T-Mobile US Inc.', 'sector': 'Communication Services', 'market_cap': 'Large'}
}

# Get all tickers from metadata
ALL_TICKERS = list(STOCKS_METADATA.keys())

def get_stocks_by_sector(sector):
    """Get all stocks in a specific sector."""
    return [ticker for ticker, info in STOCKS_METADATA.items() if info['sector'] == sector]

def get_stocks_by_market_cap(market_cap):
    """Get all stocks with a specific market cap category."""
    return [ticker for ticker, info in STOCKS_METADATA.items() if info['market_cap'] == market_cap]

def get_available_sectors():
    """Get list of all available sectors."""
    return list(set(info['sector'] for info in STOCKS_METADATA.values()))

def get_alpha_vantage_api_key():
    """Get Alpha Vantage API key from environment variables; fallback to loading project/.env."""
    api_key = os.getenv("ALPHA_VANTAGE_API_KEY")
    if api_key:
        return api_key
    
    # Fallback: try to load .env from current working dir and project root
    load_dotenv()  # CWD
    api_key = os.getenv("ALPHA_VANTAGE_API_KEY")
    if api_key:
        return api_key
    
    # Try project/.env relative to this scripts folder
    scripts_dir = os.path.dirname(os.path.abspath(__file__))           # project/scripts
    project_root = os.path.dirname(scripts_dir)                        # project/
    env_path = os.path.join(project_root, '.env')
    if os.path.exists(env_path):
        load_dotenv(env_path)
        api_key = os.getenv("ALPHA_VANTAGE_API_KEY")
        if api_key:
            return api_key
    
    print("Warning: ALPHA_VANTAGE_API_KEY not found in environment variables.")
    print("Please add ALPHA_VANTAGE_API_KEY to your .env file")
    print(f"Tried: CWD .env and {env_path}")
    return None

def download_stocks_data(selected_tickers, start_date="2025-01-01", output_filename=None):
    """
    Download stock data for selected tickers using Alpha Vantage API.
    
    Args:
        selected_tickers (list): List of ticker symbols to download
        start_date (str): Start date for data download
        output_filename (str): Custom output filename (optional)
    
    Returns:
        str: Path to the created CSV file
    """
    if not selected_tickers:
        print("No tickers selected!")
        return None
    
    api_key = get_alpha_vantage_api_key()
    if not api_key:
        return None
    
    print(f"Downloading historical stock data for {len(selected_tickers)} stocks using Alpha Vantage...")
    print(f"Selected stocks: {', '.join(selected_tickers)}")
    
    all_data = []
    
    for i, ticker in enumerate(selected_tickers):
        print(f"Downloading data for {ticker} ({i+1}/{len(selected_tickers)})...")
        
        try:
            # Download daily time series data
            url = f"https://www.alphavantage.co/query"
            params = {
                'function': 'TIME_SERIES_DAILY',
                'symbol': ticker,
                'apikey': api_key,
                'outputsize': 'full'
            }
            
            response = requests.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            if 'Error Message' in data:
                print(f"Error for {ticker}: {data['Error Message']}")
                continue
                
            if 'Note' in data:
                print(f"Rate limit reached for {ticker}: {data['Note']}")
                print("Waiting 60 seconds before next request...")
                time.sleep(60)
                continue
            
            if 'Time Series (Daily)' not in data:
                print(f"No time series data found for {ticker}")
                continue
            
            # Process the data
            time_series = data['Time Series (Daily)']
            ticker_data = []
            
            for date, values in time_series.items():
                # Convert date string to datetime
                date_obj = datetime.strptime(date, '%Y-%m-%d')
                
                # Only include data from start_date onwards
                if date_obj >= datetime.strptime(start_date, '%Y-%m-%d'):
                    ticker_data.append({
                        'Date': date,
                        'Ticker': ticker,
                        'Open': float(values['1. open']),
                        'High': float(values['2. high']),
                        'Low': float(values['3. low']),
                        'Close': float(values['4. close']),
                        'Volume': int(values['5. volume'])
                    })
            
            if ticker_data:
                all_data.extend(ticker_data)
                print(f"✓ Downloaded {len(ticker_data)} days of data for {ticker}")
            else:
                print(f"No data found for {ticker} from {start_date}")
            
            # Add delay between requests to avoid rate limiting
            if i < len(selected_tickers) - 1:  # Don't wait after the last request
                time.sleep(12)  # Alpha Vantage allows 5 requests per minute, so wait 12 seconds
                
        except requests.exceptions.RequestException as e:
            print(f"Network error for {ticker}: {e}")
        except Exception as e:
            print(f"Error processing {ticker}: {e}")
    
    if not all_data:
        print("No data downloaded for any ticker!")
        return None
    
    # Convert to DataFrame
    df = pd.DataFrame(all_data)
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values(['Ticker', 'Date']).reset_index(drop=True)
    
    print("Data has been structured successfully.")
    
    # Add technical indicators
    print("Adding technical indicators...")
    df = add_technical_indicators(df)
    
    # Add fundamental data
    print("Adding fundamental data...")
    df = add_fundamental_data(df, selected_tickers, api_key)
    
    # Add sector information
    print("Adding sector information...")
    df['Sector'] = df['Ticker'].map({ticker: info['sector'] for ticker, info in STOCKS_METADATA.items()})
    df['Company_Name'] = df['Ticker'].map({ticker: info['name'] for ticker, info in STOCKS_METADATA.items()})
    
    # Generate filename with timestamp
    if output_filename:
        filename = output_filename
    else:
        timestamp = datetime.now().strftime("%Y-%m-%d")
        filename = f"selected_stocks_{timestamp}.csv"
    
    # Save to artifacts folder
    output_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../artifacts', filename))
    df.to_csv(output_path, index=False)
    
    print(f"Data saved to: {output_path}")
    print(f"Total rows: {len(df)}")
    print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
    
    return output_path

def add_technical_indicators(df):
    """Add technical indicators to the DataFrame."""
    # ATR (Average True Range)
    high_low = df['High'] - df['Low']
    high_close = (df['High'] - df['Close'].shift()).abs()
    low_close = (df['Low'] - df['Close'].shift()).abs()
    ranges = pd.concat([high_low, high_close, low_close], axis=1)
    true_range = ranges.max(axis=1)
    df['ATR_14'] = true_range.ewm(span=14, adjust=False).mean()
    
    # RSI (Relative Strength Index)
    delta = df['Close'].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(span=14, adjust=False).mean()
    avg_loss = loss.ewm(span=14, adjust=False).mean()
    rs = avg_gain / avg_loss
    df['RSI_14'] = 100 - (100 / (1 + rs))
    
    # Moving Averages
    df['MA20'] = df.groupby('Ticker')['Close'].transform(lambda x: x.rolling(window=20).mean())
    df['MA200'] = df.groupby('Ticker')['Close'].transform(lambda x: x.rolling(window=200).mean())
    
    # Replace values for initial days with insufficient data
    df.loc[df.index < 14, 'ATR_14'] = None
    df.loc[df.index < 14, 'RSI_14'] = None
    
    return df

def add_fundamental_data(df, tickers, api_key):
    """Add fundamental data (P/E, Market Cap) using Alpha Vantage API or fallback to dummy data."""
    pe_ratios = {}
    market_caps = {}
    
    print("Fetching fundamental data...")
    
    # Try to get real data first
    for i, ticker in enumerate(tickers):
        try:
            # Get company overview (includes P/E and Market Cap)
            url = f"https://www.alphavantage.co/query"
            params = {
                'function': 'OVERVIEW',
                'symbol': ticker,
                'apikey': api_key
            }
            
            response = requests.get(url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            if 'Error Message' in data:
                print(f"Error fetching fundamentals for {ticker}: {data['Error Message']}")
                pe_ratios[ticker] = None
                market_caps[ticker] = None
                continue
                
            if 'Note' in data:
                print(f"Rate limit reached for {ticker}: {data['Note']}")
                print("Using dummy data for demonstration...")
                break
            
            # Extract P/E and Market Cap
            pe_ratios[ticker] = float(data.get('PERatio', 0)) if data.get('PERatio') else None
            market_caps[ticker] = float(data.get('MarketCapitalization', 0)) if data.get('MarketCapitalization') else None
            
            print(f"✓ Got fundamentals for {ticker}: P/E={pe_ratios[ticker]}, Market Cap={market_caps[ticker]}")
            
            # Add delay between requests
            if i < len(tickers) - 1:
                time.sleep(12)
                
        except Exception as e:
            print(f"Error fetching fundamentals for {ticker}: {e}")
            pe_ratios[ticker] = None
            market_caps[ticker] = None
    
    # If we don't have real data, use dummy data for demonstration
    if not any(pe_ratios.values()) or not any(market_caps.values()):
        print("Using dummy fundamental data for demonstration...")
        
        # Dummy P/E ratios (realistic values)
        dummy_pe = {
            'AAPL': 28.5, 'MSFT': 35.2, 'GOOG': 21.9, 'AMZN': 58.2, 'META': 28.5,
            'TSLA': 45.8, 'NVDA': 42.1, 'BRK-B': 22.3, 'V': 31.7, 'JPM': 12.8,
            'JNJ': 15.2, 'UNH': 18.9, 'XOM': 8.7, 'PG': 24.1, 'MA': 33.4,
            'HD': 19.8, 'CVX': 9.2, 'ABBV': 14.6, 'LLY': 52.3, 'MRK': 16.8,
            'AVGO': 38.9, 'PEP': 22.7, 'KO': 26.4, 'COST': 42.1, 'PFE': 12.3,
            'ADBE': 47.2, 'TMO': 29.8, 'WMT': 25.6, 'CSCO': 18.9, 'BAC': 11.2,
            'ORCL': 31.5, 'MCD': 22.8, 'AMD': 38.7, 'ABT': 19.4, 'CRM': 45.6,
            'DIS': 35.2, 'NFLX': 52.8, 'NKE': 28.9, 'INTC': 16.7, 'VZ': 8.9,
            'LIN': 42.1, 'WFC': 10.8, 'ACN': 29.4, 'DHR': 33.7, 'TXN': 24.8,
            'QCOM': 18.9, 'AMGN': 21.3, 'MDT': 16.8, 'NEE': 28.4, 'PM': 15.6,
            'UPS': 14.2, 'BMY': 13.8, 'MS': 12.9, 'RTX': 19.7, 'UNP': 22.1,
            'LOW': 18.9, 'SPGI': 31.2, 'PLD': 28.7, 'IBM': 16.4, 'GS': 11.8,
            'INTU': 42.3, 'SBUX': 25.8, 'ISRG': 38.9, 'AXP': 19.6, 'T': 7.8,
            'CAT': 17.2, 'DE': 14.8, 'BLK': 22.4, 'GE': 18.9, 'SYK': 31.7,
            'NOW': 45.2, 'AMAT': 24.8, 'ELV': 19.6, 'CI': 12.4, 'ZTS': 28.9,
            'CB': 14.2, 'SCHW': 16.8, 'ADI': 26.7, 'MDLZ': 22.1, 'MMC': 29.8,
            'LRCX': 31.2, 'GILD': 18.9, 'MO': 8.9, 'PGR': 16.7, 'BKNG': 42.8,
            'ADP': 28.9, 'LMT': 19.8, 'TGT': 21.4, 'BA': 12.3, 'USB': 11.9
        }
        
        # Dummy Market Caps (in billions)
        dummy_market_cap = {
            'AAPL': 2800, 'MSFT': 3200, 'GOOG': 1970, 'AMZN': 4400, 'META': 2470,
            'TSLA': 890, 'NVDA': 2100, 'BRK-B': 850, 'V': 580, 'JPM': 420,
            'JNJ': 380, 'UNH': 520, 'XOM': 450, 'PG': 340, 'MA': 380,
            'HD': 320, 'CVX': 280, 'ABBV': 290, 'LLY': 680, 'MRK': 210,
            'AVGO': 580, 'PEP': 240, 'KO': 260, 'COST': 320, 'PFE': 180,
            'ADBE': 280, 'TMO': 220, 'WMT': 520, 'CSCO': 190, 'BAC': 280,
            'ORCL': 320, 'MCD': 210, 'AMD': 180, 'ABT': 190, 'CRM': 220,
            'DIS': 180, 'NFLX': 280, 'NKE': 150, 'INTC': 180, 'VZ': 160,
            'LIN': 180, 'WFC': 180, 'ACN': 200, 'DHR': 180, 'TXN': 160,
            'QCOM': 190, 'AMGN': 150, 'MDT': 110, 'NEE': 120, 'PM': 140,
            'UPS': 130, 'BMY': 100, 'MS': 150, 'RTX': 140, 'UNP': 130,
            'LOW': 120, 'SPGI': 120, 'PLD': 110, 'IBM': 140, 'GS': 120,
            'INTU': 180, 'SBUX': 110, 'ISRG': 140, 'AXP': 130, 'T': 120,
            'CAT': 110, 'DE': 100, 'BLK': 110, 'GE': 120, 'SYK': 110,
            'NOW': 140, 'AMAT': 110, 'ELV': 120, 'CI': 80, 'ZTS': 90,
            'CB': 90, 'SCHW': 120, 'ADI': 90, 'MDLZ': 90, 'MMC': 80,
            'LRCX': 110, 'GILD': 90, 'MO': 80, 'PGR': 80, 'BKNG': 110,
            'ADP': 90, 'LMT': 110, 'TGT': 80, 'BA': 90, 'USB': 60
        }
        
        # Use dummy data for all tickers
        for ticker in tickers:
            pe_ratios[ticker] = dummy_pe.get(ticker, 25.0)  # Default P/E of 25
            market_caps[ticker] = dummy_market_cap.get(ticker, 100) * 1e9  # Convert to actual value
    
    # Add to DataFrame
    df['P/E'] = df['Ticker'].map(pe_ratios)
    df['Market_Cap'] = df['Ticker'].map(market_caps)
    
    return df

def save_user_selection(selected_tickers, selection_type, selection_name):
    """Save user's stock selection to docs folder."""
    selection_data = {
        'timestamp': datetime.now().isoformat(),
        'selection_type': selection_type,
        'selection_name': selection_name,
        'tickers': selected_tickers,
        'count': len(selected_tickers)
    }
    
    docs_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../docs'))
    os.makedirs(docs_path, exist_ok=True)
    
    filename = f"user_selection_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filepath = os.path.join(docs_path, filename)
    
    with open(filepath, 'w') as f:
        json.dump(selection_data, f, indent=2)
    
    print(f"Selection saved to: {filename}")
    return filepath

# Main execution for command line use
if __name__ == "__main__":
    print("=== Stock Data Downloader (Alpha Vantage) ===")
    print("This script can be used to download stock data for specific selections.")
    print("For interactive use, run the main application instead.")
    
    # Example: Download all technology stocks
    tech_stocks = get_stocks_by_sector('Technology')
    print(f"\nExample: Downloading {len(tech_stocks)} technology stocks...")
    download_stocks_data(tech_stocks[:5], output_filename="tech_stocks_example.csv")
