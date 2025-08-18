# Data loading, filtering, and inspection helpers

import pandas as pd
import os
import glob
from datetime import datetime

def get_latest_csv_file():
    """
    Get the most recent CSV file from the artifacts folder.
    Returns the path to the latest CSV file or None if no files exist.
    """
    artifacts_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../artifacts'))
    
    # Get all CSV files in artifacts folder
    csv_files = glob.glob(os.path.join(artifacts_path, "*.csv"))
    
    if not csv_files:
        return None
    
    # Sort by modification time (newest first)
    csv_files.sort(key=os.path.getmtime, reverse=True)
    
    return csv_files[0]

def load_filtered_data():
    """
    Loads the most recent stocks data CSV from artifacts folder.
    Returns a pandas DataFrame.
    """
    csv_path = get_latest_csv_file()
    
    if csv_path is None:
        print("No CSV files found in artifacts folder.")
        print("Please run stock selection and data download first.")
        return None
    
    try:
        df = pd.read_csv(csv_path)
        print(f"Loaded data from: {os.path.basename(csv_path)}")
        print(f"Data contains {len(df)} rows for {df['Ticker'].nunique()} stocks")
        return df
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

def get_available_stocks_info():
    """
    Get information about available stocks from the download script.
    Returns a dictionary with stock metadata.
    """
    try:
        # Import the stocks metadata from the download script
        import sys
        sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../scripts')))
        try:
            from download_stocks_yf import STOCKS_METADATA, get_available_sectors
        except ImportError:
            # Fallback: define basic metadata if import fails
            STOCKS_METADATA = {'AAPL': {'name': 'Apple Inc.', 'sector': 'Technology', 'market_cap': 'Large'}}
            get_available_sectors = lambda: ['Technology']
        
        return {
            'stocks': STOCKS_METADATA,
            'sectors': get_available_sectors()
        }
    except ImportError:
        print("Warning: Could not import stock metadata. Some features may be limited.")
        return None

def get_stock_selection_history():
    """
    Get the history of user's stock selections from the docs folder.
    Returns a list of selection files or None if none exist.
    """
    docs_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../docs'))
    
    if not os.path.exists(docs_path):
        return None
    
    # Get all JSON selection files
    selection_files = glob.glob(os.path.join(docs_path, "user_selection_*.json"))
    
    if not selection_files:
        return None
    
    # Sort by modification time (newest first)
    selection_files.sort(key=os.path.getmtime, reverse=True)
    
    return selection_files

def load_user_selection(selection_file):
    """
    Load a specific user selection file.
    Returns the selection data as a dictionary.
    """
    try:
        import json
        with open(selection_file, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading selection file: {e}")
        return None