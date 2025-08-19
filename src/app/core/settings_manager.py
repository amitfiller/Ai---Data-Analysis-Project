"""
Settings Manager for the Stock Analysis Project
Handles all project settings and configuration
"""

import os
import json
from typing import Dict, Any

# Define default settings
DEFAULT_SETTINGS = {
    "rows_to_print": 5,
    "show_charts": True,
    "decimal_places": 2,
    "auto_save": True,
    "data_format": "Compact"
}

class SettingsManager:
    """Manages project settings and configuration."""
    
    def __init__(self):
        self.settings = self.load_settings_from_file()
    
    def get_setting(self, key: str) -> Any:
        """Get a specific setting value."""
        return self.settings.get(key, DEFAULT_SETTINGS.get(key))
    
    def update_setting(self, key: str, value: Any) -> bool:
        """Update a specific setting value."""
        if key in DEFAULT_SETTINGS:
            self.settings[key] = value
            return True
        return False
    
    def reset_to_defaults(self) -> None:
        """Reset all settings to default values."""
        self.settings = DEFAULT_SETTINGS.copy()
    
    def save_settings_to_file(self) -> bool:
        """Save current settings to a JSON file."""
        try:
            settings_file = os.path.join(os.path.dirname(__file__), '../../../docs', 'settings.json')
            os.makedirs(os.path.dirname(settings_file), exist_ok=True)
            
            with open(settings_file, 'w') as f:
                json.dump(self.settings, f, indent=2)
            return True
        except Exception as e:
            print(f"Warning: Could not save settings: {e}")
            return False
    
    def load_settings_from_file(self) -> Dict[str, Any]:
        """Load settings from JSON file or use defaults."""
        try:
            settings_file = os.path.join(os.path.dirname(__file__), '../../../docs', 'settings.json')
            if os.path.exists(settings_file):
                with open(settings_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Warning: Could not load settings: {e}")
        
        return DEFAULT_SETTINGS.copy()
    
    def get_all_settings(self) -> Dict[str, Any]:
        """Get all current settings."""
        return self.settings.copy()
    
    def validate_setting(self, key: str, value: Any) -> bool:
        """Validate if a setting value is acceptable."""
        if key == "rows_to_print":
            return isinstance(value, int) and value > 0
        elif key == "show_charts":
            return isinstance(value, bool)
        elif key == "decimal_places":
            return isinstance(value, int) and 0 <= value <= 4
        elif key == "auto_save":
            return isinstance(value, bool)
        elif key == "data_format":
            return value in ["Compact", "Detailed", "Scientific"]
        return False
