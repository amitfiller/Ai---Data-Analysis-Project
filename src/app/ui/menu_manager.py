"""
Menu Manager for the Stock Analysis Project
Handles menu interactions and user choices
"""

import pandas as pd
from typing import Optional
from stock_selector import StockSelector

class MenuManager:
    """Manages all menu interactions and user choices."""
    
    def __init__(self):
        self.stock_selector = StockSelector()
    
    def handle_stock_selection(self) -> Optional[list]:
        """Handle stock selection menu."""
        from ui.display_utils import print_subheader, print_selection_summary
        
        print_subheader("🎯 STOCK SELECTION MENU 🎯")
        
        selected_stocks = self.stock_selector.run_selection_menu()
        
        if selected_stocks:
            print_selection_summary(selected_stocks)
            
            # Ask if user wants to save this selection
            print(f"\n💾  SAVE SELECTION:")
            save_choice = input("   Would you like to save this selection? (y/n): ").strip().lower()
            if save_choice == 'y':
                selection_name = input("   Enter a name for this selection: ").strip()
                if not selection_name:
                    selection_name = f"Selection_{len(selected_stocks)}_stocks"
                
                self.stock_selector.save_selection("Manual", selection_name)
                print(f"   ✅ Selection saved as: '{selection_name}'")
            
            return selected_stocks
        else:
            print_selection_summary([])
            return None
    
    def handle_data_loading(self, selected_stocks: list) -> Optional[pd.DataFrame]:
        """Handle data loading menu."""
        from ui.display_utils import print_subheader
        from core.download_manager import download_stocks_data
        from data import load_filtered_data
        
        if not selected_stocks:
            print(f"\n⚠️   NO STOCKS SELECTED")
            print(f"   └─ Please select stocks first (option 1)")
            return None
        
        print_subheader("📥 LOADING STOCK DATA 📥")
        print(f"   ┌─ Selected Stocks: {len(selected_stocks)} 🏢")
        print(f"   ├─ Stock List: {', '.join(selected_stocks[:5])}")
        if len(selected_stocks) > 5:
            print(f"   └─ Plus {len(selected_stocks) - 5} more...")
        else:
            print(f"   └─ All stocks listed above")
        
        # Ask user if they want to download fresh data
        print(f"\n🔄  DOWNLOAD OPTIONS:")
        download_choice = input("   Download fresh data from API? (y/n): ").strip().lower()
        
        if download_choice == 'y':
            print(f"\n🔄  DOWNLOADING FRESH DATA...")
            # Download fresh data for selected stocks
            if download_stocks_data(selected_stocks):
                print(f"\n📊  LOADING DATA INTO MEMORY...")
                # Load the newly created data
                df = load_filtered_data()
                if df is not None:
                    print(f"   ✅ Data loaded successfully!")
                    print(f"   ┌─ Total Rows: {len(df):,} 📈")
                    print(f"   ├─ Date Range: {df['Date'].min()} → {df['Date'].max()} 📅")
                    print(f"   └─ Ready for analysis! 🚀")
                    return df
                else:
                    print(f"   ❌ Failed to load data into memory")
                    return None
            else:
                print(f"   ❌ Failed to download data from API")
                return None
        else:
            print(f"\n📊  LOADING EXISTING DATA...")
            # Try to load existing data
            df = load_filtered_data()
            if df is not None:
                print(f"   ✅ Existing data loaded successfully!")
                print(f"   ┌─ Total Rows: {len(df):,} 📈")
                print(f"   ├─ Date Range: {df['Date'].min()} → {df['Date'].max()} 📅")
                print(f"   └─ Ready for analysis! 🚀")
                return df
            else:
                print(f"   ❌ No existing data found")
                print(f"   └─ Please download fresh data (select 'y' next time)")
                return None
    
    def handle_data_viewing(self, df: pd.DataFrame, settings: dict) -> None:
        """Handle data viewing menu."""
        from ui.display_utils import print_subheader, print_data_preview, print_data_summary
        
        if df is not None:
            print_subheader("📊 DATA PREVIEW & SUMMARY 📊")
            
            print_data_preview(df, settings['rows_to_print'])
            print_data_summary(df)
        else:
            print(f"\n⚠️   NO DATA LOADED")
            print(f"   └─ Please load data first (option 2) or select stocks (option 1)")
    
    def handle_chart_generation(self, df: pd.DataFrame, settings: dict) -> None:
        """Handle chart generation menu."""
        from ui.display_utils import print_subheader, print_chart_menu
        
        if df is not None:
            if settings['show_charts']:
                print_subheader("📈 CHART SELECTION MENU 📈")
                print_chart_menu()
                
                chart_choice = input(f"\n🎯  Select chart type (1-8): ").strip()
                
                from features.chart_manager import handle_chart_selection
                handle_chart_selection(df, chart_choice)
                
                input("\nPress Enter to continue...")
            else:
                print(f"\n⚠️   CHARTS ARE DISABLED")
                print(f"   └─ Enable charts in Settings (option 6) to generate visualizations")
        else:
            print(f"\n⚠️   NO DATA LOADED")
            print(f"   └─ Please load data first (option 2) or select stocks (option 1)")
    
    def handle_ai_analysis(self, df: pd.DataFrame) -> None:
        """Handle AI analysis menu."""
        from ui.display_utils import print_subheader
        from features.ai_manager import handle_ai_question, print_ai_guidance, validate_ai_question
        
        if df is not None:
            print_subheader("🤖 AI ANALYSIS & INSIGHTS 🤖")
            print_ai_guidance()
            
            question = input(f"\n🎯  Your Question: ").strip()
            
            if question:
                if validate_ai_question(question):
                    handle_ai_question(df, question)
                else:
                    print(f"\n⚠️   INVALID QUESTION")
                    print(f"   └─ Please enter a valid question (at least 5 characters)")
            else:
                print(f"\n⚠️   NO QUESTION ENTERED")
                print(f"   └─ Please enter a question to get AI insights")
        else:
            print(f"\n⚠️   NO DATA LOADED")
            print(f"   └─ Please load data first (option 2) or select stocks (option 1)")
    
    def handle_report_generation(self, df: pd.DataFrame) -> None:
        """Handle report generation menu."""
        from features.report_manager import handle_report_generation
        
        if df is not None:
            handle_report_generation(df)
        else:
            print(f"\n⚠️   NO DATA LOADED")
            print(f"   └─ Please load data first (option 2) or select stocks (option 1)")
    
    def get_selected_stocks(self) -> list:
        """Get currently selected stocks."""
        return self.stock_selector.get_selected_stocks()
