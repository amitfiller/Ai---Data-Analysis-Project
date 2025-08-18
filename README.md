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
- **Environment**: Virtual Environment (venv)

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
1. **📋 Select Stocks** - Choose stocks for analysis
2. **📥 Load Data** - Download fresh stock data
3. **📊 View Data** - Preview loaded data
4. **📈 Generate Charts** - Create visualizations
5. **🤖 Ask AI** - Get AI-powered insights
6. **⚙️ Settings** - Configure application preferences
7. **📄 Generate Report** - Create comprehensive analysis reports
8. **🚪 Exit** - Save and exit

## 📁 Project Structure

```
Ai---Data-Analysis-Project/
├── src/
│   └── app/
│       ├── main.py          # Main application entry point
│       ├── data.py          # Data loading and management
│       ├── describe.py      # Data analysis and visualization
│       ├── ai.py            # OpenAI API integration
│       ├── report.py        # Report generation
│       └── stock_selector.py # Stock selection interface
├── scripts/
│   ├── download_stocks_yf.py # Data download script
│   ├── filter_2025.py       # Data filtering utilities
│   └── reorder_ticker_first.py # Data organization
├── artifacts/               # Generated reports and outputs
├── docs/                    # User selections and settings
├── requirements.txt         # Python dependencies
├── .env                    # Environment variables (not in git)
├── .gitignore             # Git ignore rules
└── README.md              # This file
```

## 🔑 API Keys Setup

### Alpha Vantage
1. Visit [Alpha Vantage](https://www.alphavantage.co/support/#api-key)
2. Sign up for a free API key
3. Add to your `.env` file

### OpenAI
1. Visit [OpenAI Platform](https://platform.openai.com/api-keys)
2. Create an API key
3. Add to your `.env` file

## 📊 Sample Output

The application generates comprehensive reports including:
- **Stock profiles** with fundamental metrics
- **Technical analysis** with RSI and moving averages
- **AI-powered insights** and recommendations
- **Risk assessment** and market sentiment
- **Visual charts** for trend analysis

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Development Setup
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Alpha Vantage** for providing reliable stock market data
- **OpenAI** for powerful AI analysis capabilities
- **Pandas & Matplotlib** communities for excellent data science tools
- **Open source community** for inspiration and support

## 📞 Contact

- **LinkedIn**: [Amit Filler](https://www.linkedin.com/in/amit-filler-8aa88928a)
- **GitHub**: [@amitfiller](https://github.com/amitfiller)
- **Email**: amitfiller2@gmail.com

---

⭐ **Star this repository if you find it helpful!**

---

*Built with ❤️ for the financial analysis community*
