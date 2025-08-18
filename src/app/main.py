# Main menu loop for the AI + Data Analysis project

import sys
import os
from dotenv import load_dotenv
import json # Added for settings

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
        print("\n" + "="*50)
        print("           ⚙️  PROJECT SETTINGS")
        print("="*50)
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
    
    while True:
        print("\n" + "="*60)
        print("           📊 STOCK ANALYSIS PROJECT")
        print("="*60)
        
        # Display current status
        if df is not None:
            print(f"📈 Data Status: {len(df)} rows loaded for {df['Ticker'].nunique()} stocks")
            print(f"📅 Data Range: {df['Date'].min()} to {df['Date'].max()}")
        else:
            print("📈 Data Status: No data loaded")
        
        print("\nSelect an option:")
        print("1. 📋 Select Stocks")
        print("2. 📥 Load Data")
        print("3. 📊 View Data")
        print("4. 📈 Generate Charts")
        print("5. 🤖 Ask AI")
        print("6. ⚙️  Settings")
        print("7. 📄 Generate Report")
        print("8. 🚪 Exit")
        
        choice = input("Select an option (1-8): ").strip()

        if choice == "1":
            print("\n=== Stock Selection ===")
            selected_stocks = stock_selector.run_selection_menu()
            
            if selected_stocks:
                print(f"\n✓ Stock selection completed!")
                print(f"Selected {len(selected_stocks)} stocks: {', '.join(selected_stocks[:10])}")
                if len(selected_stocks) > 10:
                    print(f"... and {len(selected_stocks) - 10} more")
                
                # Ask if user wants to save this selection
                save_choice = input("\nSave this selection? (y/n): ").strip().lower()
                if save_choice == 'y':
                    selection_name = input("Enter a name for this selection: ").strip()
                    if not selection_name:
                        selection_name = f"Selection_{len(selected_stocks)}_stocks"
                    
                    stock_selector.save_selection("Manual", selection_name)
            else:
                print("No stocks selected.")
                
        elif choice == "2":
            selected_stocks = stock_selector.get_selected_stocks()
            
            if not selected_stocks:
                print("Please select stocks first (option 1).")
                continue
            
            print(f"\n=== Loading Data ===")
            print(f"Selected stocks: {', '.join(selected_stocks)}")
            
            # Download fresh data for selected stocks
            if download_stocks_data(selected_stocks):
                # Load the newly created data
                df = load_filtered_data()
                if df is not None:
                    print("✓ Data loaded successfully!")
                else:
                    print("Failed to load data.")
            else:
                print("Failed to download data.")
                
        elif choice == "3":
            if df is not None:
                print(f"\n=== Data Preview (showing {settings['rows_to_print']} rows) ===")
                print(df.head(settings['rows_to_print']).to_string(index=False))
                
                # Show data summary
                print(f"\n=== Data Summary ===")
                print(f"Total rows: {len(df)}")
                print(f"Total stocks: {df['Ticker'].nunique()}")
                print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")
                print(f"Columns: {', '.join(df.columns)}")
            else:
                print("No data loaded. Please load data first (option 2) or select stocks (option 1).")
                
        elif choice == "4":
            if df is not None:
                if settings['show_charts']:
                    print("\n=== Generating Charts ===")
                    try:
                        # Import plotting functions
                        from describe import plot_stock_data
                        plot_stock_data(df)
                        print("✅ Charts generated successfully!")
                    except Exception as e:
                        print(f"❌ Error generating charts: {e}")
                        print("You can disable charts in Settings (option 6)")
                else:
                    print("❌ Charts are disabled in settings.")
                    print("Enable charts in Settings (option 6) to generate visualizations.")
            else:
                print("No data loaded. Please load data first (option 2) or select stocks (option 1).")
                
        elif choice == "5":
            if df is not None:
                question = input("Enter your question for the AI: ").strip()
                context_facts = extract_facts_for_prompt(df)
                print("Sending question to AI... (this may take a few seconds)")
                answer = ask_ai(question, df, context_facts)
                if answer:
                    print("\nAI Answer:")
                    print(answer)
                    # Save Q&A to summary.md
                    with open(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../artifacts/summary.md')), 'a', encoding='utf-8') as f:
                        f.write(f"## Q: {question}\n\n{answer}\n\n")
                    print("(Saved to summary.md)")
                else:
                    print("AI did not return an answer.")
            else:
                print("No data loaded. Please load data first (option 2) or select stocks (option 1).")
                
        elif choice == "6":
            show_settings_menu(settings) # Pass settings to the menu function
                
        elif choice == "7":
            if df is not None:
                print("\n=== Report Generation ===")
                print("1. Generate full report")
                print("2. Preview report")
                print("3. Back to main menu")
                
                report_choice = input("Select option (1-3): ").strip()
                
                if report_choice == "1":
                    report_name = input("Enter report name (or press Enter for auto-name): ").strip()
                    if not report_name:
                        report_name = None
                    
                    print("Generating comprehensive report... (this may take a few moments)")
                    report_path = generate_report(df, report_name)
                    
                    if report_path:
                        print(f"✓ Report generated successfully!")
                        print(f"📄 Saved to: {os.path.basename(report_path)}")
                        print(f"📍 Full path: {report_path}")
                        
                        # Ask if user wants to see the report
                        view_choice = input("\nView report now? (y/n): ").strip().lower()
                        if view_choice == 'y':
                            try:
                                with open(report_path, 'r', encoding='utf-8') as f:
                                    report_content = f.read()
                                print("\n" + "="*60)
                                print("REPORT PREVIEW (first 500 characters):")
                                print("="*60)
                                print(report_content[:500] + "..." if len(report_content) > 500 else report_content)
                                print("="*60)
                            except Exception as e:
                                print(f"Could not display report: {e}")
                    else:
                        print("❌ Failed to generate report.")
                        
                elif report_choice == "2":
                    print("\n=== Report Preview ===")
                    preview = preview_report(df)
                    print(preview)
                    
                elif report_choice == "3":
                    continue
                else:
                    print("Invalid option.")
            else:
                print("No data loaded. Please load data first (option 2) or select stocks (option 1).")
                
        elif choice == "8":
            print("Exiting and saving. Goodbye!")
            sys.exit(0)
            
        else:
            print("Invalid option. Please select 1-8.")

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
        plt.show()
        
    except ImportError:
        print("Matplotlib/Seaborn not available for plotting.")
    except Exception as e:
        print(f"Error creating sector distribution plot: {e}")

if __name__ == "__main__":
    main()
