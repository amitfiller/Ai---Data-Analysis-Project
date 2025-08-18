import pandas as pd
import os
from datetime import datetime

# Support both package and direct script execution
try:
	from .ai import ask_ai, extract_facts_for_prompt
except Exception:
	from ai import ask_ai, extract_facts_for_prompt

def generate_report(df, report_name=None):
    """
    Generate a comprehensive stock analysis report combining:
    - Stock profile information
    - Technical and fundamental analysis
    - AI-generated insights and recommendations
    """
    if df is None:
        return "No data available for report generation."
    
    # Generate report name if not provided
    if not report_name:
        timestamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
        report_name = f"Stock_Analysis_Report_{timestamp}"
    
    # Create report content
    report_content = []
    
    # Header
    report_content.append("# 📊 Stock Analysis Report")
    report_content.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_content.append(f"**Data Source:** {len(df)} rows, {df['Ticker'].nunique()} stocks")
    report_content.append("")
    
    # 1. Stock Profile Section
    report_content.append("## 🏢 Stock Profile")
    stock_profile = generate_stock_profile(df)
    report_content.extend(stock_profile)
    report_content.append("")
    
    # 2. Key Analysis Section
    report_content.append("## 📈 Key Analysis")
    key_analysis = generate_key_analysis(df)
    report_content.extend(key_analysis)
    report_content.append("")
    
    # 3. AI Summary Section
    report_content.append("## 🤖 AI Analysis & Recommendations")
    ai_summary = generate_ai_summary(df)
    report_content.extend(ai_summary)
    report_content.append("")
    
    # 4. Technical Indicators Summary
    report_content.append("## 🔍 Technical Indicators Summary")
    tech_summary = generate_technical_summary(df)
    report_content.extend(tech_summary)
    report_content.append("")
    
    # 5. Risk Assessment
    report_content.append("## ⚠️ Risk Assessment")
    risk_assessment = generate_risk_assessment(df)
    report_content.extend(risk_assessment)
    report_content.append("")
    
    # Footer
    report_content.append("---")
    report_content.append("*Report generated automatically by AI + Data Analysis Project*")
    
    # Save report to file
    report_path = save_report_to_file(report_content, report_name)
    
    return report_path

def generate_stock_profile(df):
    """Generate stock profile information."""
    profile = []
    
    # Get unique stocks with their info
    unique_stocks = df.drop_duplicates('Ticker')
    
    profile.append("### Selected Stocks Overview:")
    profile.append("")
    
    for _, stock in unique_stocks.iterrows():
        ticker = stock['Ticker']
        company_name = stock.get('Company_Name', 'N/A')
        sector = stock.get('Sector', 'N/A')
        market_cap = stock.get('Market_Cap', 'N/A')
        pe_ratio = stock.get('P/E', 'N/A')
        
        profile.append(f"**{ticker} - {company_name}**")
        profile.append(f"- Sector: {sector}")
        if market_cap and not pd.isna(market_cap):
            profile.append(f"- Market Cap: ${market_cap:,.0f}")
        if pe_ratio and not pd.isna(pe_ratio):
            profile.append(f"- P/E Ratio: {pe_ratio:.2f}")
        profile.append("")
    
    return profile

def generate_key_analysis(df):
    """Generate key technical and fundamental analysis."""
    analysis = []
    
    # Price Analysis
    analysis.append("### Price Analysis:")
    price_stats = df.groupby('Ticker')['Close'].agg(['mean', 'min', 'max', 'std']).round(2)
    
    for ticker, stats in price_stats.iterrows():
        analysis.append(f"**{ticker}:**")
        analysis.append(f"- Average Price: ${stats['mean']:.2f}")
        analysis.append(f"- Price Range: ${stats['min']:.2f} - ${stats['max']:.2f}")
        analysis.append(f"- Volatility (Std): ${stats['std']:.2f}")
        analysis.append("")
    
    # Sector Distribution
    if 'Sector' in df.columns:
        analysis.append("### Sector Distribution:")
        sector_counts = df.drop_duplicates('Ticker')['Sector'].value_counts()
        for sector, count in sector_counts.items():
            analysis.append(f"- {sector}: {count} stocks")
        analysis.append("")
    
    return analysis

def generate_ai_summary(df):
    """Generate AI-powered analysis and recommendations."""
    ai_content = []
    
    # Extract facts for AI context
    context_facts = extract_facts_for_prompt(df)
    
    # Ask AI for overall market analysis
    market_question = "Based on the provided stock data, give me a comprehensive market analysis including: 1) Overall market sentiment, 2) Key trends observed, 3) Investment recommendations, 4) Risk factors to consider. Be specific and actionable."
    
    ai_response = ask_ai(market_question, df, context_facts)
    
    if ai_response and not ai_response.startswith("[AI error"):
        ai_content.append(ai_response)
    else:
        ai_content.append("AI analysis could not be generated at this time.")
        ai_content.append("Please ensure OpenAI API is properly configured.")
    
    return ai_content

def generate_technical_summary(df):
    """Generate technical indicators summary."""
    tech_content = []
    
    # RSI Analysis
    if 'RSI_14' in df.columns:
        tech_content.append("### RSI (Relative Strength Index) Analysis:")
        rsi_data = df.groupby('Ticker')['RSI_14'].agg(['mean', 'min', 'max']).round(2)
        
        for ticker, stats in rsi_data.iterrows():
            rsi_mean = stats['mean']
            if not pd.isna(rsi_mean):
                if rsi_mean > 70:
                    status = "Overbought ⚠️"
                elif rsi_mean < 30:
                    status = "Oversold 💚"
                else:
                    status = "Neutral ➡️"
                
                tech_content.append(f"**{ticker}:** Average RSI: {rsi_mean:.2f} ({status})")
        tech_content.append("")
    
    # Moving Averages
    if 'MA20' in df.columns and 'Close' in df.columns:
        tech_content.append("### Moving Averages Analysis:")
        latest_data = df.groupby('Ticker').tail(1)
        
        for _, row in latest_data.iterrows():
            ticker = row['Ticker']
            close = row['Close']
            ma20 = row.get('MA20')
            
            if not pd.isna(ma20):
                if close > ma20:
                    trend = "Above MA20 📈"
                else:
                    trend = "Below MA20 📉"
                
                tech_content.append(f"**{ticker}:** Close: ${close:.2f}, MA20: ${ma20:.2f} ({trend})")
        tech_content.append("")
    
    return tech_content

def generate_risk_assessment(df):
    """Generate risk assessment based on data."""
    risk_content = []
    
    risk_content.append("### Risk Factors Identified:")
    
    # Volatility Risk
    if 'Close' in df.columns:
        volatility = df.groupby('Ticker')['Close'].std()
        high_vol_stocks = volatility[volatility > volatility.quantile(0.8)]
        if len(high_vol_stocks) > 0:
            risk_content.append(f"**High Volatility Stocks:** {', '.join(str(x) for x in high_vol_stocks.index)}")
            risk_content.append("- These stocks show significant price fluctuations")
            risk_content.append("")
    
    # P/E Risk
    if 'P/E' in df.columns:
        pe_data = df.drop_duplicates('Ticker')['P/E']
        high_pe_stocks = pe_data[pe_data > 50]
        if len(high_pe_stocks) > 0:
            risk_content.append(f"**High P/E Stocks:** {', '.join(str(x) for x in high_pe_stocks.index)}")
            risk_content.append("- These stocks may be overvalued")
            risk_content.append("")
    
    # Missing Data Risk
    missing_data = df.isnull().sum()
    if missing_data.sum() > 0:
        risk_content.append("**Data Quality Issues:**")
        for col, missing in missing_data.items():
            if missing > 0:
                risk_content.append(f"- {col}: {missing} missing values")
        risk_content.append("")
    
    risk_content.append("### General Risk Warnings:")
    risk_content.append("- Past performance does not guarantee future results")
    risk_content.append("- Always conduct your own research before investing")
    risk_content.append("- Consider consulting with a financial advisor")
    
    return risk_content

def save_report_to_file(report_content, report_name):
    """Save the report to a markdown file."""
    # Create artifacts directory if it doesn't exist
    current_dir = os.path.dirname(os.path.abspath(__file__))
    artifacts_dir = os.path.abspath(os.path.join(current_dir, '../../artifacts'))
    os.makedirs(artifacts_dir, exist_ok=True)
    
    # Create filename
    filename = f"{report_name}.md"
    filepath = os.path.join(artifacts_dir, filename)
    
    # Write report to file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write('\n'.join(report_content))
    
    return filepath

def preview_report(df, max_lines=50):
    """Preview the first few lines of the report."""
    if df is None:
        return "No data available for report preview."
    
    # Generate report content
    report_content = []
    
    # Header
    report_content.append("# 📊 Stock Analysis Report (Preview)")
    report_content.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_content.append(f"**Data Source:** {len(df)} rows, {df['Ticker'].nunique()} stocks")
    report_content.append("")
    
    # Stock Profile (preview)
    report_content.append("## 🏢 Stock Profile")
    stock_profile = generate_stock_profile(df)
    report_content.extend(stock_profile[:20])  # First 20 lines
    
    # Add preview indicator
    report_content.append("...")
    report_content.append("*[This is a preview. Generate full report for complete analysis.]*")
    
    return '\n'.join(report_content)
