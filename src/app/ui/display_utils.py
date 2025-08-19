"""
Display Utilities for the Stock Analysis Project
Handles formatting and display of information
"""

from datetime import datetime
from typing import Optional
import pandas as pd

def print_header(title: str, width: int = 62) -> None:
    """Print a formatted header with the given title."""
    print("\n" + "╔" + "═" * width + "╗")
    print(f"║{title:^{width}}║")
    print("╚" + "═" * width + "╝")

def print_subheader(title: str, width: int = 52) -> None:
    """Print a formatted subheader with the given title."""
    print("\n" + "╔" + "═" * width + "╗")
    print(f"║{title:^{width}}║")
    print("╚" + "═" * width + "╝")

def print_data_status(df: Optional[pd.DataFrame] = None) -> None:
    """Print the current data status."""
    print(f"\n📊  DATA STATUS:")
    if df is not None:
        print(f"   ┌─ Rows Loaded: {len(df):,} 📈")
        print(f"   ├─ Stocks: {df['Ticker'].nunique()} 🏢")
        print(f"   ├─ Date Range: {df['Date'].min()} → {df['Date'].max()} 📅")
        print(f"   └─ Last Update: {datetime.now().strftime('%H:%M:%S')} ⏰")
    else:
        print(f"   └─ No data loaded yet 📭")

def print_main_menu() -> None:
    """Print the main menu options."""
    print(f"\n🎯  MAIN MENU:")
    print(f"   ┌─ 1. 📋 Select Stocks")
    print(f"   ├─ 2. 📥 Load Data")
    print(f"   ├─ 3. 📊 View Data")
    print(f"   ├─ 4. 📈 Generate Charts")
    print(f"   ├─ 5. 🤖 Ask AI")
    print(f"   ├─ 6. ⚙️  Settings")
    print(f"   ├─ 7. 📄 Generate Report")
    print(f"   └─ 8. 🚪 Exit")
    print(f"\n" + "─" * 62)

def print_chart_menu() -> None:
    """Print the chart selection menu."""
    print(f"\n📊  AVAILABLE CHARTS:")
    print(f"   ┌─ 1. 📈 Price Distribution")
    print(f"   ├─ 2. 🏢 Sector Distribution")
    print(f"   ├─ 3. 💰 Market Cap Analysis")
    print(f"   ├─ 4. 📊 P/E Ratio Distribution")
    print(f"   ├─ 5. 📉 RSI Analysis")
    print(f"   ├─ 6. 📈 Moving Averages (Removed)")
    print(f"   ├─ 7. 🎨 All Charts (Dashboard)")
    print(f"   └─ 8. ↩️  Back to Main Menu")

def print_report_menu() -> None:
    """Print the report generation menu."""
    print(f"\n📋  REPORT OPTIONS:")
    print(f"   ┌─ 1. 📊 Generate Full Report")
    print(f"   ├─ 2. 👁️  Preview Report")
    print(f"   └─ 3. ↩️  Back to Main Menu")

def print_selection_summary(selected_stocks: list) -> None:
    """Print a summary of selected stocks."""
    if selected_stocks:
        print(f"\n🎉  SELECTION COMPLETED SUCCESSFULLY!")
        print(f"   ┌─ Total Selected: {len(selected_stocks)} stocks 🏢")
        print(f"   ├─ First 10: {', '.join(selected_stocks[:10])} 📋")
        if len(selected_stocks) > 10:
            print(f"   └─ Plus {len(selected_stocks) - 10} more stocks... 📊")
        else:
            print(f"   └─ All stocks displayed above ✨")
    else:
        print(f"\n❌  NO STOCKS SELECTED")
        print(f"   └─ Please try again and select some stocks")

def print_data_preview(df: pd.DataFrame, rows_to_show: int = 5) -> None:
    """Print a preview of the data."""
    print(f"\n📋  DATA PREVIEW (showing {rows_to_show} rows):")
    print("   " + "─" * 50)
    print(df.head(rows_to_show).to_string(index=False))
    print("   " + "─" * 50)

def print_data_summary(df: pd.DataFrame) -> None:
    """Print a summary of the data."""
    print(f"\n📈  DATA SUMMARY:")
    print(f"   ┌─ Total Rows: {len(df):,} 📊")
    print(f"   ├─ Unique Stocks: {df['Ticker'].nunique()} 🏢")
    print(f"   ├─ Date Range: {df['Date'].min()} → {df['Date'].max()} 📅")
    print(f"   ├─ Columns Available: {len(df.columns)} 📋")
    print(f"   └─ Columns: {', '.join(df.columns)}")

def print_exit_message() -> None:
    """Print the exit message."""
    print(f"\n" + "╔" + "═" * 52 + "╗")
    print("║              🚪 EXITING PROJECT 🚪                 ║")
    print("╚" + "═" * 52 + "╝")
    
    print(f"\n💾  SAVING SETTINGS AND DATA...")
    print(f"   └─ All your work has been preserved")
    
    print(f"\n👋  THANK YOU FOR USING STOCK ANALYSIS PROJECT!")
    print(f"   ┌─ Your data is saved in the 'artifacts' folder")
    print(f"   ├─ Your selections are saved in the 'docs' folder")
    print(f"   └─ Come back anytime for more analysis! 🚀")
    
    print(f"\n" + "─" * 62)
    print("   Goodbye and happy investing! 💰📈")
    print("   " + "─" * 62)
