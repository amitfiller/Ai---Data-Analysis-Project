# Stock selection interface for the AI + Data Analysis project

import os
import json
from datetime import datetime
from data import get_available_stocks_info, get_stock_selection_history, load_user_selection

class StockSelector:
    def __init__(self):
        self.stocks_info = get_available_stocks_info()
        self.selected_stocks = []
        self.selection_history = get_stock_selection_history()
    
    def show_main_menu(self):
        """Display the main stock selection menu."""
        print("\n" + "="*50)
        print("           STOCK SELECTION MENU")
        print("="*50)
        print("1. Select stocks by sector")
        print("2. Select stocks by market cap")
        print("3. Search stocks by name/ticker")
        print("4. View all available stocks")
        print("5. Load previous selection")
        print("6. View selection history")
        print("7. Back to main menu")
        print("="*50)
    
    def select_by_sector(self):
        """Allow user to select stocks by sector."""
        if not self.stocks_info:
            print("Stock information not available.")
            return []
        
        sectors = self.stocks_info['sectors']
        print("\n--- Available Sectors ---")
        for i, sector in enumerate(sorted(sectors), 1):
            print(f"{i}. {sector}")
        
        try:
            choice = input(f"\nSelect sector (1-{len(sectors)}): ").strip()
            sector_idx = int(choice) - 1
            
            if 0 <= sector_idx < len(sectors):
                selected_sector = sorted(sectors)[sector_idx]
                sector_stocks = [ticker for ticker, info in self.stocks_info['stocks'].items() 
                               if info['sector'] == selected_sector]
                
                print(f"\n--- {selected_sector} Stocks ---")
                for i, ticker in enumerate(sector_stocks, 1):
                    stock_info = self.stocks_info['stocks'][ticker]
                    print(f"{i}. {ticker} - {stock_info['name']}")
                
                print(f"\nTotal: {len(sector_stocks)} stocks in {selected_sector}")
                
                # Ask if user wants all stocks in sector or specific ones
                all_or_specific = input("\nSelect all stocks in sector? (y/n): ").strip().lower()
                
                if all_or_specific == 'y':
                    self.selected_stocks = sector_stocks
                    print(f"Selected all {len(sector_stocks)} stocks in {selected_sector}")
                    return sector_stocks
                else:
                    return self.select_specific_stocks(sector_stocks, selected_sector)
            else:
                print("Invalid sector selection.")
                return []
                
        except ValueError:
            print("Please enter a valid number.")
            return []
    
    def select_by_market_cap(self):
        """Allow user to select stocks by market cap category."""
        if not self.stocks_info:
            print("Stock information not available.")
            return []
        
        market_caps = ['Large']  # Currently all stocks are large cap
        
        print("\n--- Market Cap Categories ---")
        for i, cap in enumerate(market_caps, 1):
            print(f"{i}. {cap} Cap")
        
        try:
            choice = input(f"\nSelect market cap (1-{len(market_caps)}): ").strip()
            cap_idx = int(choice) - 1
            
            if 0 <= cap_idx < len(market_caps):
                selected_cap = market_caps[cap_idx]
                cap_stocks = [ticker for ticker, info in self.stocks_info['stocks'].items() 
                             if info['market_cap'] == selected_cap]
                
                print(f"\n--- {selected_cap} Cap Stocks ---")
                for i, ticker in enumerate(cap_stocks[:20], 1):  # Show first 20
                    stock_info = self.stocks_info['stocks'][ticker]
                    print(f"{i}. {ticker} - {stock_info['name']} ({stock_info['sector']})")
                
                if len(cap_stocks) > 20:
                    print(f"... and {len(cap_stocks) - 20} more stocks")
                
                print(f"\nTotal: {len(cap_stocks)} {selected_cap} cap stocks")
                
                # Ask if user wants all stocks or specific ones
                all_or_specific = input("\nSelect all stocks in category? (y/n): ").strip().lower()
                
                if all_or_specific == 'y':
                    self.selected_stocks = cap_stocks
                    print(f"Selected all {len(cap_stocks)} {selected_cap} cap stocks")
                    return cap_stocks
                else:
                    return self.select_specific_stocks(cap_stocks, f"{selected_cap} Cap")
            else:
                print("Invalid market cap selection.")
                return []
                
        except ValueError:
            print("Please enter a valid number.")
            return []
    
    def search_stocks(self):
        """Allow user to search stocks by name or ticker."""
        if not self.stocks_info:
            print("Stock information not available.")
            return []
        
        search_term = input("\nEnter stock name or ticker to search: ").strip().upper()
        
        if len(search_term) < 2:
            print("Please enter at least 2 characters to search.")
            return []
        
        # Search by ticker
        ticker_matches = [ticker for ticker in self.stocks_info['stocks'].keys() 
                         if search_term in ticker]
        
        # Search by company name
        name_matches = [ticker for ticker, info in self.stocks_info['stocks'].items() 
                       if search_term in info['name'].upper()]
        
        # Combine and remove duplicates
        all_matches = list(set(ticker_matches + name_matches))
        
        if not all_matches:
            print(f"No stocks found matching '{search_term}'")
            return []
        
        print(f"\n--- Search Results for '{search_term}' ---")
        for i, ticker in enumerate(all_matches, 1):
            stock_info = self.stocks_info['stocks'][ticker]
            print(f"{i}. {ticker} - {stock_info['name']} ({stock_info['sector']})")
        
        return self.select_specific_stocks(all_matches, f"Search: {search_term}")
    
    def select_specific_stocks(self, available_stocks, selection_name):
        """Allow user to select specific stocks from a list."""
        print(f"\n--- Select Stocks from {selection_name} ---")
        print("Enter stock numbers separated by commas (e.g., 1,3,5)")
        print("Or enter 'all' to select all stocks")
        
        choice = input("Your selection: ").strip()
        
        if choice.lower() == 'all':
            self.selected_stocks = available_stocks
            print(f"Selected all {len(available_stocks)} stocks")
            return available_stocks
        
        try:
            selected_indices = [int(x.strip()) - 1 for x in choice.split(',')]
            selected_stocks = []
            
            for idx in selected_indices:
                if 0 <= idx < len(available_stocks):
                    selected_stocks.append(available_stocks[idx])
                else:
                    print(f"Invalid index: {idx + 1}")
            
            if selected_stocks:
                self.selected_stocks = selected_stocks
                print(f"Selected {len(selected_stocks)} stocks: {', '.join(selected_stocks)}")
                return selected_stocks
            else:
                print("No valid stocks selected.")
                return []
                
        except ValueError:
            print("Please enter valid numbers separated by commas.")
            return []
    
    def view_all_stocks(self):
        """Display all available stocks organized by sector."""
        if not self.stocks_info:
            print("Stock information not available.")
            return []
        
        print("\n--- All Available Stocks by Sector ---")
        
        sectors = sorted(self.stocks_info['sectors'])
        for sector in sectors:
            sector_stocks = [ticker for ticker, info in self.stocks_info['stocks'].items() 
                           if info['sector'] == sector]
            
            print(f"\n{sector} ({len(sector_stocks)} stocks):")
            for i, ticker in enumerate(sector_stocks, 1):
                stock_info = self.stocks_info['stocks'][ticker]
                print(f"  {i:2d}. {ticker} - {stock_info['name']}")
        
        print(f"\nTotal: {len(self.stocks_info['stocks'])} stocks across {len(sectors)} sectors")
        
        # Ask if user wants to select stocks
        select_choice = input("\nWould you like to select stocks? (y/n): ").strip().lower()
        
        if select_choice == 'y':
            return self.select_specific_stocks(list(self.stocks_info['stocks'].keys()), "All Stocks")
        else:
            return []
    
    def load_previous_selection(self):
        """Load a previous stock selection."""
        if not self.selection_history:
            print("No previous selections found.")
            return []
        
        print("\n--- Previous Selections ---")
        for i, selection_file in enumerate(self.selection_history, 1):
            selection_data = load_user_selection(selection_file)
            if selection_data:
                timestamp = selection_data.get('timestamp', 'Unknown')
                selection_type = selection_data.get('selection_type', 'Unknown')
                tickers = selection_data.get('tickers', [])
                print(f"{i}. {selection_type} - {len(tickers)} stocks ({timestamp[:10]})")
        
        try:
            choice = input(f"\nSelect previous selection (1-{len(self.selection_history)}): ").strip()
            selection_idx = int(choice) - 1
            
            if 0 <= selection_idx < len(self.selection_history):
                selection_data = load_user_selection(self.selection_history[selection_idx])
                if selection_data:
                    self.selected_stocks = selection_data.get('tickers', [])
                    print(f"Loaded selection: {len(self.selected_stocks)} stocks")
                    return self.selected_stocks
            else:
                print("Invalid selection.")
                return []
                
        except ValueError:
            print("Please enter a valid number.")
            return []
    
    def view_selection_history(self):
        """Display detailed selection history."""
        if not self.selection_history:
            print("No selection history found.")
            return
        
        print("\n--- Selection History ---")
        for i, selection_file in enumerate(self.selection_history, 1):
            selection_data = load_user_selection(selection_file)
            if selection_data:
                print(f"\n{i}. {selection_data.get('selection_name', 'Unknown')}")
                print(f"   Type: {selection_data.get('selection_type', 'Unknown')}")
                print(f"   Stocks: {len(selection_data.get('tickers', []))}")
                print(f"   Date: {selection_data.get('timestamp', 'Unknown')}")
                print(f"   Tickers: {', '.join(selection_data.get('tickers', [])[:10])}")
                if len(selection_data.get('tickers', [])) > 10:
                    print(f"   ... and {len(selection_data.get('tickers', [])) - 10} more")
    
    def save_selection(self, selection_type, selection_name):
        """Save the current selection to docs folder."""
        if not self.selected_stocks:
            print("No stocks selected to save.")
            return None
        
        selection_data = {
            'timestamp': datetime.now().isoformat(),
            'selection_type': selection_type,
            'selection_name': selection_name,
            'tickers': self.selected_stocks,
            'count': len(self.selected_stocks)
        }
        
        docs_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../docs'))
        os.makedirs(docs_path, exist_ok=True)
        
        filename = f"user_selection_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        filepath = os.path.join(docs_path, filename)
        
        try:
            with open(filepath, 'w') as f:
                json.dump(selection_data, f, indent=2)
            
            print(f"Selection saved to: {filename}")
            return filepath
        except Exception as e:
            print(f"Error saving selection: {e}")
            return None
    
    def get_selected_stocks(self):
        """Return the currently selected stocks."""
        return self.selected_stocks
    
    def run_selection_menu(self):
        """Run the main stock selection interface."""
        while True:
            self.show_main_menu()
            choice = input("Select an option (1-7): ").strip()
            
            if choice == "1":
                self.select_by_sector()
            elif choice == "2":
                self.select_by_market_cap()
            elif choice == "3":
                self.search_stocks()
            elif choice == "4":
                self.view_all_stocks()
            elif choice == "5":
                self.load_previous_selection()
            elif choice == "6":
                self.view_selection_history()
            elif choice == "7":
                break
            else:
                print("Invalid option. Please select 1-7.")
            
            if self.selected_stocks:
                print(f"\nCurrent selection: {len(self.selected_stocks)} stocks")
                print(f"Selected: {', '.join(self.selected_stocks[:10])}")
                if len(self.selected_stocks) > 10:
                    print(f"... and {len(self.selected_stocks) - 10} more")
        
        return self.selected_stocks
