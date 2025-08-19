"""
Main entry point for the AI + Data Analysis project
Refactored version using modular architecture
"""

import sys
import os
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables
def load_environment():
    """Load environment variables from .env file."""
    current_dir = os.path.dirname(os.path.abspath(__file__))  # project/src/app
    project_root = os.path.dirname(os.path.dirname(current_dir))  # project/
    env_path = os.path.join(project_root, '.env')
    
    # Try to load from current working directory and calculated path
    load_dotenv()  # Current working directory
    load_dotenv(env_path)  # Calculated path
    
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

def main():
    """Main application entry point."""
    # Load environment variables
    load_environment()
    
    # Import required modules
    try:
        from data import load_filtered_data
        from core.settings_manager import SettingsManager
        from ui.menu_manager import MenuManager
        from ui.settings_menu import show_settings_menu
        from ui.display_utils import print_header, print_data_status, print_main_menu, print_exit_message
    except ImportError as e:
        print(f"Error importing required modules: {e}")
        print("Please ensure all modules are properly installed.")
        sys.exit(1)
    
    # Initialize managers
    df = None
    settings_manager = SettingsManager()
    menu_manager = MenuManager()
    
    print("🚀 Starting Stock Analysis Project...")
    
    # Main application loop
    while True:
        # Display header and status
        print_header("🚀 STOCK ANALYSIS PROJECT 🚀")
        print_data_status(df)
        print_main_menu()
        
        choice = input("Select an option (1-8): ").strip()
        
        try:
            if choice == "1":
                # Stock Selection
                selected_stocks = menu_manager.handle_stock_selection()
                
            elif choice == "2":
                # Load Data
                selected_stocks = menu_manager.get_selected_stocks()
                df = menu_manager.handle_data_loading(selected_stocks)
                
            elif choice == "3":
                # View Data
                menu_manager.handle_data_viewing(df, settings_manager.get_all_settings())
                
            elif choice == "4":
                # Generate Charts
                menu_manager.handle_chart_generation(df, settings_manager.get_all_settings())
                
            elif choice == "5":
                # Ask AI
                menu_manager.handle_ai_analysis(df)
                
            elif choice == "6":
                # Settings
                show_settings_menu(settings_manager)
                
            elif choice == "7":
                # Generate Report
                menu_manager.handle_report_generation(df)
                
            elif choice == "8":
                # Exit
                print_exit_message()
                
                # Save settings before exit
                if settings_manager.get_setting('auto_save'):
                    settings_manager.save_settings_to_file()
                
                sys.exit(0)
                
            else:
                print(f"\n⚠️   INVALID OPTION")
                print(f"   └─ Please select a number between 1-8")
                
        except KeyboardInterrupt:
            print("\n\n⚠️  Interrupted by user")
            print("Exiting gracefully...")
            sys.exit(0)
        except Exception as e:
            print(f"\n❌  UNEXPECTED ERROR:")
            print(f"   └─ {e}")
            print("Please try again or contact support if the problem persists.")
        
        # Pause before next iteration (except for exit)
        if choice != "8":
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
