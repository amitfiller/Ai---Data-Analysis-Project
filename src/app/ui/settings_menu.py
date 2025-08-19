"""
Settings Menu for the Stock Analysis Project
Handles the settings menu and user interactions
"""

from core.settings_manager import SettingsManager

def show_settings_menu(settings_manager: SettingsManager) -> None:
    """Display and manage project settings."""
    while True:
        print("\n" + "╔" + "═" * 52 + "╗")
        print("║              ⚙️  PROJECT SETTINGS ⚙️              ║")
        print("╚" + "═" * 52 + "╝")
        
        settings = settings_manager.get_all_settings()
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
            handle_rows_setting(settings_manager)
        elif choice == "2":
            handle_charts_setting(settings_manager)
        elif choice == "3":
            handle_decimal_setting(settings_manager)
        elif choice == "4":
            handle_auto_save_setting(settings_manager)
        elif choice == "5":
            handle_data_format_setting(settings_manager)
        elif choice == "6":
            handle_reset_settings(settings_manager)
        elif choice == "7":
            handle_save_settings(settings_manager)
        elif choice == "8":
            print("Returning to main menu...")
            break
        else:
            print("❌ Invalid choice. Please select 1-8.")
        
        input("\nPress Enter to continue...")

def handle_rows_setting(settings_manager: SettingsManager) -> None:
    """Handle rows to print setting."""
    current_rows = settings_manager.get_setting('rows_to_print')
    rows = input(f"Enter rows to print (current: {current_rows}): ").strip()
    
    if rows.isdigit():
        new_rows = int(rows)
        if new_rows > 0:
            if settings_manager.update_setting('rows_to_print', new_rows):
                print(f"✅ Rows to print updated to: {new_rows}")
            else:
                print("❌ Failed to update setting")
        else:
            print("❌ Please enter a positive number")
    else:
        print("❌ Please enter a valid number")

def handle_charts_setting(settings_manager: SettingsManager) -> None:
    """Handle show charts setting."""
    current_charts = settings_manager.get_setting('show_charts')
    chart = input(f"Show charts? (y/n, current: {'y' if current_charts else 'n'}): ").strip().lower()
    
    if chart in ['y', 'n']:
        new_value = (chart == 'y')
        if settings_manager.update_setting('show_charts', new_value):
            print(f"✅ Charts display: {'ON' if new_value else 'OFF'}")
        else:
            print("❌ Failed to update setting")
    else:
        print("❌ Please enter 'y' or 'n'")

def handle_decimal_setting(settings_manager: SettingsManager) -> None:
    """Handle decimal places setting."""
    current_decimals = settings_manager.get_setting('decimal_places')
    decimals = input(f"Enter decimal places (current: {current_decimals}): ").strip()
    
    if decimals.isdigit():
        new_decimals = int(decimals)
        if 0 <= new_decimals <= 4:
            if settings_manager.update_setting('decimal_places', new_decimals):
                print(f"✅ Decimal places updated to: {new_decimals}")
            else:
                print("❌ Failed to update setting")
        else:
            print("❌ Please enter a number between 0-4")
    else:
        print("❌ Please enter a valid number")

def handle_auto_save_setting(settings_manager: SettingsManager) -> None:
    """Handle auto-save setting."""
    current_auto_save = settings_manager.get_setting('auto_save')
    auto_save = input(f"Auto-save? (y/n, current: {'y' if current_auto_save else 'n'}): ").strip().lower()
    
    if auto_save in ['y', 'n']:
        new_value = (auto_save == 'y')
        if settings_manager.update_setting('auto_save', new_value):
            print(f"✅ Auto-save: {'ON' if new_value else 'OFF'}")
        else:
            print("❌ Failed to update setting")
    else:
        print("❌ Please enter 'y' or 'n'")

def handle_data_format_setting(settings_manager: SettingsManager) -> None:
    """Handle data format setting."""
    current_format = settings_manager.get_setting('data_format')
    print("\nData format options:")
    print("1. Compact (1,234.56)")
    print("2. Detailed (1,234.567)")
    print("3. Scientific (1.23e+03)")
    
    format_choice = input(f"Select format (current: {current_format}): ").strip()
    
    if format_choice in ['1', '2', '3']:
        formats = {1: 'Compact', 2: 'Detailed', 3: 'Scientific'}
        new_format = formats[int(format_choice)]
        
        if settings_manager.update_setting('data_format', new_format):
            print(f"✅ Data format updated to: {new_format}")
        else:
            print("❌ Failed to update setting")
    else:
        print("❌ Please select 1, 2, or 3")

def handle_reset_settings(settings_manager: SettingsManager) -> None:
    """Handle reset to defaults setting."""
    confirm = input("Are you sure you want to reset all settings to defaults? (y/n): ").strip().lower()
    
    if confirm == 'y':
        settings_manager.reset_to_defaults()
        print("✅ All settings reset to defaults")
    else:
        print("❌ Reset cancelled")

def handle_save_settings(settings_manager: SettingsManager) -> None:
    """Handle save settings."""
    if settings_manager.save_settings_to_file():
        print("✅ Settings saved to file")
    else:
        print("❌ Failed to save settings")
