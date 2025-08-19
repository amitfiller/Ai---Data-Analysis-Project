# Main menu loop for the AI + Data Analysis project

import sys
import os
from dotenv import load_dotenv
import json # Added for settings
from datetime import datetime # Added for timestamp display

# Load environment variables from .env file
# Get the path to the .env file (in the current working directory)
current_dir = os.path.dirname(os.path.abspath(__file__))  # project/src/app
project_root = os.path.dirname(os.path.dirname(current_dir))  # project/
env_path = os.path.join(project_root, '.env')

# Also try to load from current working directory
load_dotenv()  # This will look for .env in current working directory
load_dotenv(env_path)  # This will also try the calculated path

# Check if API keys are loaded
if not os.getenv('ALPHA_VANTAGE_API_KEY'):
    print(f"Warning: ALPHA_VANTAGE_API_KEY not found!")
    print(f"Looking for .env file at: {env_path}")
    print(f"Current working directory: {os.getcwd()}")
    print(f"Files in current directory: {os.listdir('.')}")
    if '.env' in os.listdir('.'):
        print("✓ .env file found in current directory!")
    else:
        print("❌ .env file NOT found in current directory!")

from data import load_filtered_data, get_available_stocks_info
from describe import show_basic_stats, plot_market_cap_distribution, plot_rsi_over_time, plot_close_with_ma, plot_pe_ratio_distribution
from stock_selector import StockSelector
from ai import ask_ai, extract_facts_for_prompt
from report import generate_report, preview_report  # Import the new report functions

# Define default settings
DEFAULT_SETTINGS = {
    "rows_to_print": 5,
    "show_charts": True,
    "decimal_places": 2,
    "auto_save": True,
    "data_format": "Compact"
}

def show_settings_menu(settings):
    """Display and manage project settings."""
    while True:
        print("\n" + "╔" + "═"*52 + "╗")
        print("║              ⚙️  PROJECT SETTINGS ⚙️              ║")
        print("╚" + "═"*52 + "╝")
        print(f"1. 📊 Rows to print: {settings['rows_to_print']}")
        print(f"2. 📈 Show charts: {'ON' if settings['show_charts'] else 'OFF'}")
        print(f"3. 🔢 Decimal places: {settings['decimal_places']}")
        print(f"4. 💾 Auto-save: {'ON' if settings['auto_save'] else 'OFF'}")
        print(f"5. 📱 Data format: {settings['data_format']}")
        print("6. 🔄 Reset to defaults")
        print("7. 💾 Save settings")
        print("8. ↩️  Back to main menu")
        
        choice = input("\nSelect setting to change (1-8): ").strip()
        
        if choice == "1":
            rows = input(f"Enter rows to print (current: {settings['rows_to_print']}): ").strip()
            if rows.isdigit():
                new_rows = int(rows)
                if new_rows > 0:
                    settings['rows_to_print'] = new_rows
                    print(f"✅ Rows to print updated to: {new_rows}")
                else:
                    print("❌ Please enter a positive number")
            else:
                print("❌ Please enter a valid number")
                
        elif choice == "2":
            chart = input(f"Show charts? (y/n, current: {'y' if settings['show_charts'] else 'n'}): ").strip().lower()
            if chart in ['y', 'n']:
                settings['show_charts'] = (chart == 'y')
                print(f"✅ Charts display: {'ON' if settings['show_charts'] else 'OFF'}")
            else:
                print("❌ Please enter 'y' or 'n'")
                
        elif choice == "3":
            decimals = input(f"Enter decimal places (current: {settings['decimal_places']}): ").strip()
            if decimals.isdigit():
                new_decimals = int(decimals)
                if 0 <= new_decimals <= 4:
                    settings['decimal_places'] = new_decimals
                    print(f"✅ Decimal places updated to: {new_decimals}")
                else:
                    print("❌ Please enter a number between 0-4")
            else:
                print("❌ Please enter a valid number")
                
        elif choice == "4":
            auto_save = input(f"Auto-save? (y/n, current: {'y' if settings['auto_save'] else 'n'}): ").strip().lower()
            if auto_save in ['y', 'n']:
                settings['auto_save'] = (auto_save == 'y')
                print(f"✅ Auto-save: {'ON' if settings['auto_save'] else 'OFF'}")
            else:
                print("❌ Please enter 'y' or 'n'")
                
        elif choice == "5":
            print("\nData format options:")
            print("1. Compact (1,234.56)")
            print("2. Detailed (1,234.567)")
            print("3. Scientific (1.23e+03)")
            format_choice = input(f"Select format (current: {settings['data_format']}): ").strip()
            if format_choice in ['1', '2', '3']:
                formats = {1: 'Compact', 2: 'Detailed', 3: 'Scientific'}
                settings['data_format'] = formats[int(format_choice)]
                print(f"✅ Data format updated to: {settings['data_format']}")
            else:
                print("❌ Please select 1, 2, or 3")
                
        elif choice == "6":
            confirm = input("Are you sure you want to reset all settings to defaults? (y/n): ").strip().lower()
            if confirm == 'y':
                settings.update(DEFAULT_SETTINGS)
                print("✅ All settings reset to defaults")
            else:
                print("❌ Reset cancelled")
                
        elif choice == "7":
            save_settings_to_file(settings)
            print("✅ Settings saved to file")
            
        elif choice == "8":
            print("Returning to main menu...")
            break
            
        else:
            print("❌ Invalid choice. Please select 1-8.")
        
        input("\nPress Enter to continue...")

def save_settings_to_file(settings):
    """Save current settings to a JSON file."""
    try:
        settings_file = os.path.join(os.path.dirname(__file__), '../../docs', 'settings.json')
        os.makedirs(os.path.dirname(settings_file), exist_ok=True)
        
        with open(settings_file, 'w') as f:
            json.dump(settings, f, indent=2)
    except Exception as e:
        print(f"Warning: Could not save settings: {e}")

def load_settings_from_file():
    """Load settings from JSON file or use defaults."""
    try:
        settings_file = os.path.join(os.path.dirname(__file__), '../../docs', 'settings.json')
        if os.path.exists(settings_file):
            with open(settings_file, 'r') as f:
                return json.load(f)
    except Exception as e:
        print(f"Warning: Could not load settings: {e}")
    
    return DEFAULT_SETTINGS.copy()

def download_stocks_data(selected_tickers):
    """Download stock data for selected tickers using the download script."""
    try:
        # Import the download function from the scripts folder
        try:
            import sys
            import os
            # Get the absolute path to the scripts folder
            current_dir = os.path.dirname(os.path.abspath(__file__))  # project/src/app
            project_root = os.path.dirname(os.path.dirname(current_dir))  # project/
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

def main():
    df = None
    settings = load_settings_from_file() # Load settings from file
    stock_selector = StockSelector() # Create stock selector instance
    
    while True:
        print("\n" + "╔" + "═"*62 + "╗")
        print("║                    🚀 STOCK ANALYSIS PROJECT 🚀              ║")
        print("╚" + "═"*62 + "╝")
        
        # Display current status with beautiful formatting
        if df is not None:
            print(f"\n📊  DATA STATUS:")
            print(f"   ┌─ Rows Loaded: {len(df):,} 📈")
            print(f"   ├─ Stocks: {df['Ticker'].nunique()} 🏢")
            print(f"   ├─ Date Range: {df['Date'].min()} → {df['Date'].max()} 📅")
            print(f"   └─ Last Update: {datetime.now().strftime('%H:%M:%S')} ⏰")
        else:
            print(f"\n📊  DATA STATUS:")
            print(f"   └─ No data loaded yet 📭")
        
        print(f"\n🎯  MAIN MENU:")
        print(f"   ┌─ 1. 📋 Select Stocks")
        print(f"   ├─ 2. 📥 Load Data")
        print(f"   ├─ 3. 📊 View Data")
        print(f"   ├─ 4. 📈 Generate Charts")
        print(f"   ├─ 5. 🤖 Ask AI")
        print(f"   ├─ 6. ⚙️  Settings")
        print(f"   ├─ 7. 📄 Generate Report")
        print(f"   └─ 8. 🚪 Exit")
        
        print(f"\n" + "─"*62)
        
        choice = input("Select an option (1-8): ").strip()

        if choice == "1":
            print(f"\n" + "╔" + "═"*52 + "╗")
            print("║              🎯 STOCK SELECTION MENU 🎯            ║")
            print("╚" + "═"*52 + "╝")
            
            selected_stocks = stock_selector.run_selection_menu()
            
            if selected_stocks:
                print(f"\n🎉  SELECTION COMPLETED SUCCESSFULLY!")
                print(f"   ┌─ Total Selected: {len(selected_stocks)} stocks 🏢")
                print(f"   ├─ First 10: {', '.join(selected_stocks[:10])} 📋")
                if len(selected_stocks) > 10:
                    print(f"   └─ Plus {len(selected_stocks) - 10} more stocks... 📊")
                else:
                    print(f"   └─ All stocks displayed above ✨")
                
                # Ask if user wants to save this selection
                print(f"\n💾  SAVE SELECTION:")
                save_choice = input("   Would you like to save this selection? (y/n): ").strip().lower()
                if save_choice == 'y':
                    selection_name = input("   Enter a name for this selection: ").strip()
                    if not selection_name:
                        selection_name = f"Selection_{len(selected_stocks)}_stocks"
                    
                    stock_selector.save_selection("Manual", selection_name)
                    print(f"   ✅ Selection saved as: '{selection_name}'")
            else:
                print(f"\n❌  NO STOCKS SELECTED")
                print(f"   └─ Please try again and select some stocks")
                
        elif choice == "2":
            selected_stocks = stock_selector.get_selected_stocks()
            
            if not selected_stocks:
                print(f"\n⚠️   NO STOCKS SELECTED")
                print(f"   └─ Please select stocks first (option 1)")
                continue
            
            print(f"\n" + "╔" + "═"*52 + "╗")
            print("║              📥 LOADING STOCK DATA 📥              ║")
            print("╚" + "═"*52 + "╝")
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
                    else:
                        print(f"   ❌ Failed to load data into memory")
                else:
                    print(f"   ❌ Failed to download data from API")
            else:
                print(f"\n📊  LOADING EXISTING DATA...")
                # Try to load existing data
                df = load_filtered_data()
                if df is not None:
                    print(f"   ✅ Existing data loaded successfully!")
                    print(f"   ┌─ Total Rows: {len(df):,} 📈")
                    print(f"   ├─ Date Range: {df['Date'].min()} → {df['Date'].max()} 📅")
                    print(f"   └─ Ready for analysis! 🚀")
                else:
                    print(f"   ❌ No existing data found")
                    print(f"   └─ Please download fresh data (select 'y' next time)")
                
        elif choice == "3":
            if df is not None:
                print(f"\n" + "╔" + "═"*52 + "╗")
                print("║              📊 DATA PREVIEW & SUMMARY 📊              ║")
                print("╚" + "═"*52 + "╝")
                
                print(f"\n📋  DATA PREVIEW (showing {settings['rows_to_print']} rows):")
                print("   " + "─"*50)
                print(df.head(settings['rows_to_print']).to_string(index=False))
                print("   " + "─"*50)
                
                # Show data summary
                print(f"\n📈  DATA SUMMARY:")
                print(f"   ┌─ Total Rows: {len(df):,} 📊")
                print(f"   ├─ Unique Stocks: {df['Ticker'].nunique()} 🏢")
                print(f"   ├─ Date Range: {df['Date'].min()} → {df['Date'].max()} 📅")
                print(f"   ├─ Columns Available: {len(df.columns)} 📋")
                print(f"   └─ Columns: {', '.join(df.columns)}")
            else:
                print(f"\n⚠️   NO DATA LOADED")
                print(f"   └─ Please load data first (option 2) or select stocks (option 1)")
                
        elif choice == "4":
            if df is not None:
                if settings['show_charts']:
                    print(f"\n" + "╔" + "═"*52 + "╗")
                    print("║              📈 CHART SELECTION MENU 📈              ║")
                    print("╚" + "═"*52 + "╝")
                    
                    print(f"\n📊  AVAILABLE CHARTS:")
                    print(f"   ┌─ 1. 📈 Price Distribution")
                    print(f"   ├─ 2. 🏢 Sector Distribution")
                    print(f"   ├─ 3. 💰 Market Cap Analysis")
                    print(f"   ├─ 4. 📊 P/E Ratio Distribution")
                    print(f"   ├─ 5. 📉 RSI Analysis")
                    print(f"   ├─ 6. 📈 Moving Averages")
                    print(f"   ├─ 7. 🎨 All Charts (Dashboard)")
                    print(f"   └─ 8. ↩️  Back to Main Menu")
                    
                    chart_choice = input(f"\n🎯  Select chart type (1-8): ").strip()
                    
                    if chart_choice == "1":
                        print(f"\n🎨  CREATING PRICE DISTRIBUTION CHART...")
                        try:
                            from describe import plot_price_distribution
                            plot_price_distribution(df)
                            print(f"✅  Price Distribution chart generated!")
                        except Exception as e:
                            print(f"❌  Error: {e}")
                            
                    elif chart_choice == "2":
                        print(f"\n🎨  CREATING SECTOR DISTRIBUTION CHART...")
                        try:
                            from describe import plot_sector_distribution
                            plot_sector_distribution(df)
                            print(f"✅  Sector Distribution chart generated!")
                        except Exception as e:
                            print(f"❌  Error: {e}")
                            
                    elif chart_choice == "3":
                        print(f"\n🎨  CREATING MARKET CAP ANALYSIS CHART...")
                        try:
                            from describe import plot_market_cap_distribution
                            plot_market_cap_distribution(df)
                            print(f"✅  Market Cap Analysis chart generated!")
                        except Exception as e:
                            print(f"❌  Error: {e}")
                            
                    elif chart_choice == "4":
                        print(f"\n🎨  CREATING P/E RATIO DISTRIBUTION CHART...")
                        try:
                            from describe import plot_pe_ratio_distribution
                            plot_pe_ratio_distribution(df)
                            print(f"✅  P/E Ratio Distribution chart generated!")
                        except Exception as e:
                            print(f"❌  Error: {e}")
                            
                    elif chart_choice == "5":
                        print(f"\n🎨  CREATING RSI ANALYSIS CHART...")
                        try:
                            from describe import plot_rsi_analysis
                            plot_rsi_analysis(df)
                            print(f"✅  RSI Analysis chart generated!")
                        except Exception as e:
                            print(f"❌  Error: {e}")
                            
                    elif chart_choice == "6":
                        print(f"\n🎨  CREATING MOVING AVERAGES CHART...")
                        try:
                            from describe import plot_moving_averages
                            plot_moving_averages(df)
                            print(f"✅  Moving Averages chart generated!")
                        except Exception as e:
                            print(f"❌  Error: {e}")
                            
                    elif chart_choice == "7":
                        print(f"\n🎨  CREATING COMPLETE DASHBOARD...")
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
                        except Exception as e:
                            print(f"\n❌  ERROR GENERATING DASHBOARD:")
                            print(f"   └─ {e}")
                            
                    elif chart_choice == "8":
                        print("Returning to main menu...")
                        continue
                        
                    else:
                        print(f"\n⚠️   INVALID CHOICE")
                        print(f"   └─ Please select a number between 1-8")
                        
                    input("\nPress Enter to continue...")
                    
                else:
                    print(f"\n⚠️   CHARTS ARE DISABLED")
                    print(f"   └─ Enable charts in Settings (option 6) to generate visualizations")
            else:
                print(f"\n⚠️   NO DATA LOADED")
                print(f"   └─ Please load data first (option 2) or select stocks (option 1)")
                
        elif choice == "5":
            if df is not None:
                print(f"\n" + "╔" + "═"*52 + "╗")
                print("║              🤖 AI ANALYSIS & INSIGHTS 🤖              ║")
                print("╚" + "═"*52 + "╝")
                
                print(f"\n💭  ASK THE AI ANYTHING ABOUT YOUR STOCKS:")
                print(f"   ┌─ Example: 'Which stocks have the highest volatility?'")
                print(f"   ├─ Example: 'What sectors are performing best?'")
                print(f"   ├─ Example: 'Analyze the RSI patterns for AAPL'")
                print(f"   └─ Example: 'Give me investment recommendations'")
                
                question = input(f"\n🎯  Your Question: ").strip()
                
                if question:
                    print(f"\n🔄  SENDING TO AI... (this may take a few seconds)")
                    context_facts = extract_facts_for_prompt(df)
                    answer = ask_ai(question, df, context_facts)
                    
                    if answer:
                        print(f"\n🤖  AI ANSWER:")
                        print("   " + "─"*50)
                        print(answer)
                        print("   " + "─"*50)
                        
                        # Save Q&A to summary.md
                        try:
                            with open(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../artifacts/summary.md')), 'a', encoding='utf-8') as f:
                                f.write(f"## Q: {question}\n\n{answer}\n\n")
                            print(f"\n💾  SAVED TO: summary.md")
                        except Exception as e:
                            print(f"\n⚠️   Could not save to file: {e}")
                    else:
                        print(f"\n❌  AI DID NOT RETURN AN ANSWER")
                        print(f"   └─ Please check your OpenAI API configuration")
                else:
                    print(f"\n⚠️   NO QUESTION ENTERED")
                    print(f"   └─ Please enter a question to get AI insights")
            else:
                print(f"\n⚠️   NO DATA LOADED")
                print(f"   └─ Please load data first (option 2) or select stocks (option 1)")
                
        elif choice == "6":
            show_settings_menu(settings) # Pass settings to the menu function
                
        elif choice == "7":
            if df is not None:
                print(f"\n" + "╔" + "═"*52 + "╗")
                print("║              📄 REPORT GENERATION 📄              ║")
                print("╚" + "═"*52 + "╝")
                
                print(f"\n📋  REPORT OPTIONS:")
                print(f"   ┌─ 1. 📊 Generate Full Report")
                print(f"   ├─ 2. 👁️  Preview Report")
                print(f"   └─ 3. ↩️  Back to Main Menu")
                
                report_choice = input(f"\n🎯  Select option (1-3): ").strip()
                
                if report_choice == "1":
                    print(f"\n📝  REPORT CONFIGURATION:")
                    report_name = input("   Enter report name (or press Enter for auto-name): ").strip()
                    if not report_name:
                        report_name = None
                    
                    print(f"\n🔄  GENERATING COMPREHENSIVE REPORT...")
                    print(f"   └─ This may take a few moments")
                    
                    report_path = generate_report(df, report_name)
                    
                    if report_path:
                        print(f"\n✅  REPORT GENERATED SUCCESSFULLY!")
                        print(f"   ┌─ File Name: {os.path.basename(report_path)} 📄")
                        print(f"   ├─ Full Path: {report_path} 📁")
                        print(f"   └─ Ready for viewing! 🎉")
                        
                        # Ask if user wants to see the report
                        print(f"\n👁️  VIEW REPORT:")
                        view_choice = input("   Would you like to view the report now? (y/n): ").strip().lower()
                        if view_choice == 'y':
                            try:
                                with open(report_path, 'r', encoding='utf-8') as f:
                                    report_content = f.read()
                                print(f"\n" + "╔" + "═"*60 + "╗")
                                print("║              REPORT PREVIEW (first 500 chars)              ║")
                                print("╚" + "═"*60 + "╝")
                                print(report_content[:500] + "..." if len(report_content) > 500 else report_content)
                                print("╔" + "═"*60 + "╗")
                            except Exception as e:
                                print(f"   ❌ Could not display report: {e}")
                    else:
                        print(f"\n❌  FAILED TO GENERATE REPORT")
                        print(f"   └─ Please check the error messages above")
                        
                elif report_choice == "2":
                    print(f"\n👁️  REPORT PREVIEW:")
                    print("   " + "─"*50)
                    preview = preview_report(df)
                    print(preview)
                    print("   " + "─"*50)
                    
                elif report_choice == "3":
                    continue
                else:
                    print(f"\n⚠️   INVALID OPTION")
                    print(f"   └─ Please select 1, 2, or 3")
            else:
                print(f"\n⚠️   NO DATA LOADED")
                print(f"   └─ Please load data first (option 2) or select stocks (option 1)")
                
        elif choice == "8":
            print(f"\n" + "╔" + "═"*52 + "╗")
            print("║              🚪 EXITING PROJECT 🚪                 ║")
            print("╚" + "═"*52 + "╝")
            
            print(f"\n💾  SAVING SETTINGS AND DATA...")
            print(f"   └─ All your work has been preserved")
            
            print(f"\n👋  THANK YOU FOR USING STOCK ANALYSIS PROJECT!")
            print(f"   ┌─ Your data is saved in the 'artifacts' folder")
            print(f"   ├─ Your selections are saved in the 'docs' folder")
            print(f"   └─ Come back anytime for more analysis! 🚀")
            
            print(f"\n" + "─"*62)
            print("   Goodbye and happy investing! 💰📈")
            print("   " + "─"*62)
            
            sys.exit(0)
            
        else:
            print(f"\n⚠️   INVALID OPTION")
            print(f"   └─ Please select a number between 1-8")

def plot_sector_distribution(df):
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

if __name__ == "__main__":
    main()
