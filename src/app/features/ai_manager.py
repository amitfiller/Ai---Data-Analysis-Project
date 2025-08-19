"""
AI Manager for the Stock Analysis Project
Handles AI interactions and analysis
"""

import os
import pandas as pd
from typing import Optional

def handle_ai_question(df: pd.DataFrame, question: str) -> Optional[str]:
    """Handle AI question and return answer."""
    try:
        from ai import ask_ai, extract_facts_for_prompt
        
        print(f"\n🔄  SENDING TO AI... (this may take a few seconds)")
        context_facts = extract_facts_for_prompt(df)
        answer = ask_ai(question, df, context_facts)
        
        if answer:
            print(f"\n🤖  AI ANSWER:")
            print("   " + "─" * 50)
            print(answer)
            print("   " + "─" * 50)
            
            # Save Q&A to summary.md
            save_ai_interaction(question, answer)
            return answer
        else:
            print(f"\n❌  AI DID NOT RETURN AN ANSWER")
            print(f"   └─ Please check your OpenAI API configuration")
            return None
            
    except Exception as e:
        print(f"\n❌  ERROR WITH AI ANALYSIS:")
        print(f"   └─ {e}")
        return None

def save_ai_interaction(question: str, answer: str) -> bool:
    """Save AI interaction to summary.md file."""
    try:
        summary_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../artifacts/summary.md'))
        
        with open(summary_path, 'a', encoding='utf-8') as f:
            f.write(f"## Q: {question}\n\n{answer}\n\n")
        
        print(f"\n💾  SAVED TO: summary.md")
        return True
        
    except Exception as e:
        print(f"\n⚠️   Could not save to file: {e}")
        return False

def get_ai_examples() -> list:
    """Get example AI questions for user guidance."""
    return [
        "Which stocks have the highest volatility?",
        "What sectors are performing best?",
        "Analyze the RSI patterns for AAPL",
        "Give me investment recommendations",
        "Which stocks have the lowest P/E ratios?",
        "What's the correlation between market cap and performance?",
        "Identify oversold stocks based on RSI",
        "Compare performance across different sectors"
    ]

def print_ai_guidance() -> None:
    """Print AI usage guidance for users."""
    examples = get_ai_examples()
    
    print(f"\n💭  ASK THE AI ANYTHING ABOUT YOUR STOCKS:")
    for i, example in enumerate(examples[:4], 1):
        print(f"   ┌─ Example {i}: '{example}'")
    print(f"   └─ Example 5: '{examples[4]}'")
    
    print(f"\n💡  TIPS:")
    print(f"   ┌─ Be specific about what you want to analyze")
    print(f"   ├─ Mention specific stocks or sectors if relevant")
    print(f"   ├─ Ask for comparisons or patterns")
    print(f"   └─ Request actionable insights and recommendations")

def validate_ai_question(question: str) -> bool:
    """Validate if the AI question is appropriate."""
    if not question or question.strip() == "":
        return False
    
    # Check for minimum length
    if len(question.strip()) < 5:
        return False
    
    # Check for inappropriate content (basic filtering)
    inappropriate_words = ['hack', 'illegal', 'fraud', 'scam']
    question_lower = question.lower()
    
    for word in inappropriate_words:
        if word in question_lower:
            return False
    
    return True
