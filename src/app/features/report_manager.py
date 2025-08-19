"""
Report Manager for the Stock Analysis Project
Handles report generation and management
"""

import os
import pandas as pd
from typing import Optional

def handle_report_generation(df: pd.DataFrame) -> None:
    """Handle the report generation menu and options."""
    from ui.display_utils import print_report_menu
    
    print_report_menu()
    
    report_choice = input(f"\n🎯  Select option (1-3): ").strip()
    
    if report_choice == "1":
        generate_full_report(df)
    elif report_choice == "2":
        preview_report_content(df)
    elif report_choice == "3":
        print("Returning to main menu...")
        return
    else:
        print(f"\n⚠️   INVALID OPTION")
        print(f"   └─ Please select 1, 2, or 3")

def generate_full_report(df: pd.DataFrame) -> None:
    """Generate a full comprehensive report."""
    try:
        from report import generate_report
        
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
            offer_report_preview(report_path)
        else:
            print(f"\n❌  FAILED TO GENERATE REPORT")
            print(f"   └─ Please check the error messages above")
            
    except Exception as e:
        print(f"\n❌  ERROR GENERATING REPORT:")
        print(f"   └─ {e}")

def preview_report_content(df: pd.DataFrame) -> None:
    """Preview the report content."""
    try:
        from report import preview_report
        
        print(f"\n👁️  REPORT PREVIEW:")
        print("   " + "─" * 50)
        preview = preview_report(df)
        print(preview)
        print("   " + "─" * 50)
        
    except Exception as e:
        print(f"\n❌  ERROR PREVIEWING REPORT:")
        print(f"   └─ {e}")

def offer_report_preview(report_path: str) -> None:
    """Offer to show the report preview to the user."""
    print(f"\n👁️  VIEW REPORT:")
    view_choice = input("   Would you like to view the report now? (y/n): ").strip().lower()
    
    if view_choice == 'y':
        try:
            with open(report_path, 'r', encoding='utf-8') as f:
                report_content = f.read()
            
            print(f"\n" + "╔" + "═" * 60 + "╗")
            print("║              REPORT PREVIEW (first 500 chars)              ║")
            print("╚" + "═" * 60 + "╝")
            
            preview_text = report_content[:500] + "..." if len(report_content) > 500 else report_content
            print(preview_text)
            
            print("╔" + "═" * 60 + "╗")
            
        except Exception as e:
            print(f"   ❌ Could not display report: {e}")

def get_report_status(df: pd.DataFrame) -> dict:
    """Get the current status for report generation."""
    if df is None:
        return {
            "status": "no_data",
            "message": "No data loaded for report generation"
        }
    
    return {
        "status": "ready",
        "rows": len(df),
        "stocks": df['Ticker'].nunique(),
        "date_range": f"{df['Date'].min()} to {df['Date'].max()}",
        "columns": len(df.columns)
    }

def validate_report_requirements(df: pd.DataFrame) -> bool:
    """Validate if the data meets requirements for report generation."""
    if df is None or len(df) == 0:
        return False
    
    required_columns = ['Ticker', 'Date', 'Close']
    for col in required_columns:
        if col not in df.columns:
            return False
    
    return True
