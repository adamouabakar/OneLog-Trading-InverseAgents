import os
from dotenv import load_dotenv

load_dotenv()

CONFIG = {
    "PROJECT_NAME": "OneLog-Trading-InverseAgents",
    "SYMBOLS": ["XAUUSD", "BTCUSD"],
    "TIMEFRAME": "M15",
    "RISK_PER_TRADE": 0.008,
    "MAX_DAILY_RISK": 0.035,
    "MIN_TRADES_PER_DAY": 5,
    "MAX_TRADES_PER_DAY": 15,
    "COMPOUNDING": True,
    "GROQ_MODEL": "llama-3.3-70b-versatile",  # Production 70B (remplace llama-3.1-70b-versatile)
    "GROQ_API_KEY": os.getenv("GROQ_API_KEY"),
    "DATA_SOURCE": "yfinance",
}