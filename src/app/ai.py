
import os
import openai
from openai import OpenAI
from dotenv import load_dotenv

# טעינת משתני סביבה
load_dotenv()

def ask_ai(question, df=None, context_facts=None, max_tokens=800, temperature=0.4):
    """
    Send a question and context to the OpenAI API and return the answer.
    Optionally include summary stats or facts from the DataFrame.
    """
    # בדיקת מפתח API
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "[Error: OPENAI_API_KEY not set. Please create a .env file with your API key.]"

    # יצירת לקוח OpenAI
    client = OpenAI(api_key=api_key)
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    # הכנת הקשר מהנתונים אם קיים
    context_content = ""
    if context_facts:
        context_content = f"\n\nContext about the data:\n{context_facts}"
    
    # הכנת הודעת המערכת
    system_content = (
        "You are a professional financial analyst and stock market expert.\n"
        "Analyze the provided data and answer questions about stocks, market trends, and investment insights.\n"
        "Provide clear, informative, and actionable advice based on the data context.\n"
        "Use financial terminology appropriately and explain complex concepts in simple terms.\n"
        "Always base your analysis on the data provided and mention any limitations or assumptions."
    )

    # הכנת הודעת המשתמש
    user_content = f"Question: {question}{context_content}"

    messages = [
        {
            "role": "system",
            "content": system_content
        },
        {
            "role": "user",
            "content": user_content
        }
    ]

    try:
        resp = client.chat.completions.create(
            model=model,
            messages=messages,
            max_tokens=max_tokens,
            temperature=temperature,
        )
        return (resp.choices[0].message.content or "").strip()
    except Exception as e:
        return f"[AI error: {e}]"

def extract_facts_for_prompt(df):
    """
    Extract comprehensive summary stats and facts for prompt context.
    """
    if df is None:
        return "No data loaded."

    facts = []

    # Basic data info
    facts.append(f"Dataset contains {len(df)} rows of data")
    facts.append(f"Number of unique stocks: {df['Ticker'].nunique()}")
    facts.append(f"Date range: {df['Date'].min()} to {df['Date'].max()}")

    # Columns available
    facts.append(f"Available data columns: {', '.join(df.columns)}")

    # Stock information
    if 'Sector' in df.columns:
        sectors = df.drop_duplicates('Ticker')['Sector'].value_counts()
        facts.append(f"Stocks by sector: {dict(sectors)}")

    # Price statistics
    if 'Close' in df.columns:
        price_stats = df.groupby('Ticker')['Close'].agg(['mean', 'min', 'max']).round(2)
        facts.append(f"Price statistics (mean/min/max): {dict(price_stats)}")

    # Technical indicators
    if 'RSI_14' in df.columns:
        rsi_stats = df.groupby('Ticker')['RSI_14'].agg(['mean', 'min', 'max']).round(2)
        facts.append(f"RSI statistics (mean/min/max): {dict(rsi_stats)}")

    if 'P/E' in df.columns:
        pe_stats = df.drop_duplicates('Ticker')['P/E'].describe()
        facts.append(f"P/E ratio statistics: Mean={pe_stats['mean']:.2f}, Min={pe_stats['min']:.2f}, Max={pe_stats['max']:.2f}")

    # Missing values
    missing_data = df.isnull().sum()
    if missing_data.sum() > 0:
        facts.append(f"Missing data: {dict(missing_data[missing_data > 0])}")

    return '\n'.join(facts)

def generate_stock_summary(df, ticker=None):
    """
    Generate a comprehensive summary of stock data for AI analysis.
    """
    if df is None:
        return "No data available for analysis."

    if ticker:
        stock_data = df[df['Ticker'] == ticker]
        if len(stock_data) == 0:
            return f"No data found for ticker {ticker}"
    else:
        stock_data = df

    summary = []

    # Basic overview
    summary.append(f"Data Summary:")
    summary.append(f"- Total records: {len(stock_data)}")
    summary.append(f"- Unique stocks: {stock_data['Ticker'].nunique()}")

    if ticker:
        summary.append(f"- Focus stock: {ticker}")

    # Price analysis
    if 'Close' in stock_data.columns:
        price_data = stock_data.groupby('Ticker')['Close'].agg(['mean', 'min', 'max', 'std']).round(2)
        summary.append(f"\nPrice Analysis:")
        for tick, stats in price_data.iterrows():
            summary.append(f"- {tick}: Avg=${stats['mean']}, Range=${stats['min']}-${stats['max']}, Volatility={stats['std']:.2f}")

    # Technical indicators
    if 'RSI_14' in stock_data.columns:
        rsi_data = stock_data.groupby('Ticker')['RSI_14'].agg(['mean', 'min', 'max']).round(2)
        summary.append(f"\nRSI Analysis:")
        for tick, stats in rsi_data.iterrows():
            summary.append(f"- {tick}: Avg RSI={stats['mean']}, Range={stats['min']}-{stats['max']}")

    # Sector distribution
    if 'Sector' in stock_data.columns:
        sector_dist = stock_data.drop_duplicates('Ticker')['Sector'].value_counts()
        summary.append(f"\nSector Distribution:")
        for sector, count in sector_dist.items():
            summary.append(f"- {sector}: {count} stocks")

    return '\n'.join(summary)
