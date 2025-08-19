"""
Download Manager for the Stock Analysis Project
Handles downloading stock data from APIs
"""

import sys
import os
from typing import List, Optional

def download_stocks_data(selected_tickers: List[str]) -> bool:
    """Download stock data for selected tickers using the download script."""
    try:
        # Import the download function from the scripts folder
        try:
            # Get the absolute path to the scripts folder
            current_dir = os.path.dirname(os.path.abspath(__file__))  # project/src/app/core
            project_root = os.path.dirname(os.path.dirname(os.path.dirname(current_dir)))  # project/
            scripts_dir = os.path.join(project_root, 'scripts')  # project/scripts
            
            # Add scripts directory to Python path
            if scripts_dir not in sys.path:
                sys.path.insert(0, scripts_dir)
            
            from download_stocks_yf import download_stocks_data as download_func
        except ImportError as e:
            print(f"Error: Could not import download script: {e}")
            print(f"Scripts directory: {scripts_dir}")
            print("Please ensure the download_stocks_yf.py file exists in the scripts folder.")
            return False
        
        print(f"Downloading data for {len(selected_tickers)} selected stocks...")
        csv_path = download_func(selected_tickers)
        
        if csv_path:
            print(f"Data downloaded successfully to: {os.path.basename(csv_path)}")
            return True
        else:
            print("Failed to download data.")
            return False
            
    except ImportError as e:
        print(f"Error importing download script: {e}")
        return False
    except Exception as e:
        print(f"Error downloading data: {e}")
        return False

def check_download_availability() -> bool:
    """Check if download functionality is available."""
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(os.path.dirname(os.path.dirname(current_dir)))
        scripts_dir = os.path.join(project_root, 'scripts')
        download_script = os.path.join(scripts_dir, 'download_stocks_yf.py')
        
        return os.path.exists(download_script)
    except Exception:
        return False

def get_download_script_path() -> Optional[str]:
    """Get the path to the download script."""
    try:
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(os.path.dirname(os.path.dirname(current_dir)))
        scripts_dir = os.path.join(project_root, 'scripts')
        return scripts_dir
    except Exception:
        return None
