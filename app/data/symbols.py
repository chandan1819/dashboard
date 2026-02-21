# NSE Symbols from Angel Broking API
# This file now uses symbols fetched from Angel Broking instrument master

def get_default_symbols():
    """
    Get default NSE symbols from Angel Broking API
    Falls back to hardcoded list if API is unavailable
    """
    try:
        from app.utils.instrument_cache import get_nifty_50_symbols
        symbols = get_nifty_50_symbols()
        if symbols and len(symbols) > 0:
            return symbols
    except Exception as e:
        print(f"Warning: Could not fetch symbols from Angel Broking API: {e}")
    
    # Fallback to hardcoded Nifty 50 list
    return FALLBACK_NIFTY_50


# Fallback Nifty 50 symbols (used if API is unavailable)
FALLBACK_NIFTY_50 = [
    "RELIANCE",
    "TCS",
    "HDFCBANK",
    "INFY",
    "ICICIBANK",
    "HINDUNILVR",
    "ITC",
    "SBIN",
    "BHARTIARTL",
    "BAJFINANCE",
    "KOTAKBANK",
    "LT",
    "HCLTECH",
    "AXISBANK",
    "ASIANPAINT",
    "MARUTI",
    "SUNPHARMA",
    "TITAN",
    "ULTRACEMCO",
    "NESTLEIND",
    "WIPRO",
    "ADANIENT",
    "ONGC",
    "NTPC",
    "POWERGRID",
    "TATATECH",
    "TATASTEEL",
    "BAJAJFINSV",
    "M&M",
    "TECHM",
    "COALINDIA",
    "HINDALCO",
    "INDUSINDBK",
    "JSWSTEEL",
    "GRASIM",
    "CIPLA",
    "DRREDDY",
    "EICHERMOT",
    "APOLLOHOSP",
    "DIVISLAB",
    "HEROMOTOCO",
    "BRITANNIA",
    "TATACONSUM",
    "BAJAJ-AUTO",
    "ADANIPORTS",
    "BPCL",
    "SHRIRAMFIN",
    "LTIM",
    "SBILIFE",
    "HDFCLIFE",
]

# Default symbols - dynamically loaded from Angel Broking
DEFAULT_NSE_SYMBOLS = get_default_symbols()
