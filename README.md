# 📊 AI-Powered Stock Analysis Project

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-brightgreen.svg)](https://github.com/amitfiller/Ai---Data-Analysis-Project)

> **Advanced stock market analysis tool combining real-time data, AI insights, and comprehensive reporting for informed investment decisions.**

## 🚀 Features

### 📈 **Data Analysis**
- **Real-time stock data** from Alpha Vantage API
- **Technical indicators**: RSI, Moving Averages (MA20, MA200), ATR
- **Fundamental metrics**: P/E Ratio, Market Cap, Sector classification
- **Historical data** from 2025 onwards with daily updates

### 🤖 **AI Integration**
- **OpenAI GPT-4 integration** for market analysis
- **Intelligent insights** and investment recommendations
- **Risk assessment** and trend analysis
- **Natural language queries** about stock performance

### 🎯 **Stock Selection**
- **Dynamic stock picker** with sector-based filtering
- **Market cap filtering** for different investment strategies
- **Custom stock lists** with save/load functionality
- **S&P 500 focus** with major technology, healthcare, and financial stocks

### 📊 **Visualization & Reporting**
- **Interactive charts** using Matplotlib and Seaborn
- **Comprehensive reports** in Markdown format
- **Data previews** with customizable row limits
- **Export functionality** for further analysis

### ⚙️ **User Experience**
- **Interactive CLI** with intuitive menu system
- **Customizable settings** (charts, data format, display options)
- **Progress tracking** and status updates
- **Error handling** with helpful user guidance

## 🛠️ Technology Stack

- **Backend**: Python 3.8+
- **Data Processing**: Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn
- **APIs**: Alpha Vantage (stock data), OpenAI (AI analysis)
- **Data Storage**: CSV, JSON
- **Architecture**: Modular design with separation of concerns

## 📋 Prerequisites

- Python 3.8 or higher
- Alpha Vantage API key
- OpenAI API key
- Git (for version control)

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone https://github.com/amitfiller/Ai---Data-Analysis-Project.git
cd Ai---Data-Analysis-Project
```

### 2. Set Up Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the project root:
```env
# OpenAI API Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini

# Alpha Vantage API Configuration
ALPHA_VANTAGE_API_KEY=your_alpha_vantage_api_key_here
```

**⚠️ Important**: Never commit your `.env` file to version control!

## 💻 Usage

### Quick Start
```bash
# Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Run the application
python src/app/main.py
```

### Main Menu Options
1. **Select Stocks** - Choose stocks by sector, market cap, or custom selection
2. **Load Data** - Download historical data from Alpha Vantage API
3. **View Data** - Preview and analyze loaded stock data
4. **Generate Charts** - Create visualizations and dashboards
5. **Ask AI** - Get AI-powered insights and recommendations
6. **Settings** - Configure display and chart preferences
7. **Generate Report** - Create comprehensive analysis reports
8. **Exit** - Save settings and exit

## 🏗️ Project Architecture

### **Modular Design Structure**
```
src/app/
├── main.py                    # Main application entry point
├── ui/                        # User interface components
│   ├── display_utils.py       # Display formatting utilities
│   ├── menu_manager.py        # Menu handling and navigation
│   └── settings_menu.py       # Settings configuration
├── core/                      # Core business logic
│   ├── settings_manager.py    # Application settings management
│   └── download_manager.py    # Data download orchestration
└── features/                  # Feature modules
    ├── ai_manager.py          # AI integration and analysis
    ├── chart_manager.py       # Chart generation and management
    └── report_manager.py      # Report generation and formatting
```

### **Key Benefits**
- **Separation of Concerns**: Each module has a specific responsibility
- **Maintainability**: Easy to modify and extend individual components
- **Testability**: Modular structure enables unit testing
- **Scalability**: New features can be added without affecting existing code

## 📊 Data Sources

- **Stock Data**: Alpha Vantage API (real-time and historical)
- **AI Analysis**: OpenAI GPT-4 for intelligent insights
- **Technical Indicators**: Calculated from price data (RSI, MA, ATR)
- **Fundamental Data**: P/E ratios, market capitalization

## 🔒 Security & Privacy

- **API Keys**: Stored securely in `.env` file (never committed)
- **Data Privacy**: No personal data is collected or stored
- **Rate Limiting**: Respects API rate limits to avoid service disruption

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 📞 Contact

- **GitHub**: [@amitfiller](https://github.com/amitfiller)
- **Project**: [AI + Data Analysis Project](https://github.com/amitfiller/Ai---Data-Analysis-Project)

## 🙏 Acknowledgments

- **Alpha Vantage** for providing comprehensive stock market data
- **OpenAI** for powerful AI analysis capabilities
- **Python Community** for excellent libraries and tools

---

**⭐ Star this repository if you find it helpful!**

**📈 Happy investing and data analysis! 🚀**
