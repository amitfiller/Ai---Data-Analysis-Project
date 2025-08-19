"""
Chart Manager for the Stock Analysis Project
Handles creation and management of charts
"""

import pandas as pd
from typing import Optional

def create_price_distribution_chart(df: pd.DataFrame) -> bool:
    """Create price distribution chart."""
    try:
        from describe import plot_price_distribution
        plot_price_distribution(df)
        print(f"✅  Price Distribution chart generated!")
        return True
    except Exception as e:
        print(f"❌  Error: {e}")
        return False

def create_sector_distribution_chart(df: pd.DataFrame) -> bool:
    """Create sector distribution chart."""
    try:
        from describe import plot_sector_distribution
        plot_sector_distribution(df)
        print(f"✅  Sector Distribution chart generated!")
        return True
    except Exception as e:
        print(f"❌  Error: {e}")
        return False

def create_market_cap_chart(df: pd.DataFrame) -> bool:
    """Create market cap analysis chart."""
    try:
        from describe import plot_market_cap_distribution
        plot_market_cap_distribution(df)
        print(f"✅  Market Cap Analysis chart generated!")
        return True
    except Exception as e:
        print(f"❌  Error: {e}")
        return False

def create_pe_ratio_chart(df: pd.DataFrame) -> bool:
    """Create P/E ratio distribution chart."""
    try:
        from describe import plot_pe_ratio_distribution
        plot_pe_ratio_distribution(df)
        print(f"✅  P/E Ratio Distribution chart generated!")
        return True
    except Exception as e:
        print(f"❌  Error: {e}")
        return False

def create_rsi_chart(df: pd.DataFrame) -> bool:
    """Create RSI analysis chart."""
    try:
        from describe import plot_rsi_analysis
        plot_rsi_analysis(df)
        print(f"✅  RSI Analysis chart generated!")
        return True
    except Exception as e:
        print(f"❌  Error: {e}")
        return False

def create_moving_averages_chart(df: pd.DataFrame) -> bool:
    """Create moving averages chart."""
    try:
        from describe import plot_moving_averages
        plot_moving_averages(df)
        print(f"✅  Moving Averages chart generated!")
        return True
    except Exception as e:
        print(f"❌  Error: {e}")
        return False

def create_dashboard(df: pd.DataFrame) -> bool:
    """Create complete dashboard with all charts."""
    try:
        from describe import plot_stock_data
        plot_stock_data(df)
        print(f"\n✅  ALL CHARTS GENERATED SUCCESSFULLY!")
        print(f"   ┌─ Price Distribution 📊")
        print(f"   ├─ Sector Distribution 🏢")
        print(f"   ├─ Market Cap Analysis 💰")
        print(f"   ├─ P/E Ratio Distribution 📈")
        print(f"   ├─ RSI Analysis 📉")
        print(f"   └─ Moving Averages 📊")
        print(f"\n   🎯 Dashboard is now displayed!")
        return True
    except Exception as e:
        print(f"\n❌  ERROR GENERATING DASHBOARD:")
        print(f"   └─ {e}")
        return False

def plot_sector_distribution(df: pd.DataFrame) -> None:
    """Plot the distribution of stocks across sectors."""
    try:
        import matplotlib.pyplot as plt
        import seaborn as sns
        
        sector_counts = df.drop_duplicates('Ticker')['Sector'].value_counts()
        
        plt.figure(figsize=(12, 6))
        sector_counts.plot(kind='bar', color='skyblue', edgecolor='black')
        plt.title('Distribution of Selected Stocks by Sector')
        plt.xlabel('Sector')
        plt.ylabel('Number of Stocks')
        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()
        plt.grid(True, alpha=0.3)
        plt.show(block=False)
        
    except ImportError:
        print("Matplotlib/Seaborn not available for plotting.")
    except Exception as e:
        print(f"Error creating sector distribution plot: {e}")

def handle_chart_selection(df: pd.DataFrame, chart_choice: str) -> bool:
    """Handle chart selection and creation."""
    if chart_choice == "1":
        return create_price_distribution_chart(df)
    elif chart_choice == "2":
        return create_sector_distribution_chart(df)
    elif chart_choice == "3":
        return create_market_cap_chart(df)
    elif chart_choice == "4":
        return create_pe_ratio_chart(df)
    elif chart_choice == "5":
        return create_rsi_chart(df)
    elif chart_choice == "6":
        return create_moving_averages_chart(df)
    elif chart_choice == "7":
        return create_dashboard(df)
    elif chart_choice == "8":
        print("Returning to main menu...")
        return True
    else:
        print(f"\n⚠️   INVALID CHOICE")
        print(f"   └─ Please select a number between 1-8")
        return False
