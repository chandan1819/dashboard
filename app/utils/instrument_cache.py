"""
Instrument token cache for Angel Broking
Downloads and caches symbol tokens from Angel Broking master file
"""
import json
import os
from typing import Optional, Dict, List
from pathlib import Path
import urllib.request
from logzero import logger

INSTRUMENT_URL = "https://margincalculator.angelbroking.com/OpenAPI_File/files/OpenAPIScripMaster.json"
CACHE_FILE = Path(__file__).parent.parent.parent / "instrument_cache.json"


class InstrumentCache:
    """Cache for instrument tokens"""
    
    def __init__(self):
        self.instruments: Dict[str, Dict] = {}
        self.loaded = False
    
    def load(self, force_refresh: bool = False) -> bool:
        """Load instruments from cache or download"""
        if self.loaded and not force_refresh:
            return True
        
        # Try to load from cache first
        if not force_refresh and CACHE_FILE.exists():
            try:
                with open(CACHE_FILE, 'r') as f:
                    data = json.load(f)
                    self.instruments = data
                    self.loaded = True
                    logger.info(f"✅ Loaded {len(self.instruments)} instruments from cache")
                    return True
            except Exception as e:
                logger.warning(f"Failed to load cache: {e}")
        
        # Download fresh data
        return self.download()
    
    def download(self) -> bool:
        """Download instrument master from Angel Broking"""
        try:
            logger.info(f"Downloading instruments from {INSTRUMENT_URL}...")
            
            with urllib.request.urlopen(INSTRUMENT_URL, timeout=30) as response:
                data = json.loads(response.read().decode('utf-8'))
            
            if not isinstance(data, list):
                logger.error("Invalid instrument data format")
                return False
            
            # Build lookup dictionary: symbol -> instrument data
            # Focus on NSE equity instruments
            instruments = {}
            for item in data:
                try:
                    # NSE equity instruments have symbol ending with -EQ
                    if item.get('exch_seg') == 'NSE':
                        symbol_full = item.get('symbol', '').strip()
                        if symbol_full.endswith('-EQ'):
                            # Extract base symbol (remove -EQ suffix)
                            symbol = symbol_full[:-3]
                            instruments[symbol] = {
                                'token': item.get('token'),
                                'symbol': symbol,
                                'name': item.get('name', ''),
                                'trading_symbol': symbol_full,
                                'lot_size': item.get('lotsize', 1),
                                'tick_size': item.get('tick_size', 0.05),
                            }
                except Exception as e:
                    continue
            
            self.instruments = instruments
            self.loaded = True
            
            # Save to cache
            try:
                with open(CACHE_FILE, 'w') as f:
                    json.dump(instruments, f, indent=2)
                logger.info(f"✅ Downloaded and cached {len(instruments)} NSE instruments")
            except Exception as e:
                logger.warning(f"Failed to save cache: {e}")
            
            return True
            
        except Exception as e:
            logger.error(f"❌ Failed to download instruments: {e}")
            return False
    
    def get_token(self, symbol: str) -> Optional[str]:
        """Get token for a symbol"""
        if not self.loaded:
            self.load()
        
        instrument = self.instruments.get(symbol.upper())
        if instrument:
            return instrument.get('token')
        
        return None
    
    def get_instrument(self, symbol: str) -> Optional[Dict]:
        """Get full instrument data for a symbol"""
        if not self.loaded:
            self.load()
        
        return self.instruments.get(symbol.upper())
    
    def get_all_symbols(self) -> List[str]:
        """Get list of all available NSE symbols"""
        if not self.loaded:
            self.load()
        
        return list(self.instruments.keys())
    
    def get_nifty_50_symbols(self) -> List[str]:
        """
        Get Nifty 50 symbols from Angel Broking instruments
        Returns symbols that are likely part of Nifty 50 based on common names
        """
        if not self.loaded:
            self.load()
        
        # Common Nifty 50 symbols (as of 2024)
        nifty_50_list = [
            "RELIANCE", "TCS", "HDFCBANK", "INFY", "ICICIBANK",
            "HINDUNILVR", "ITC", "SBIN", "BHARTIARTL", "BAJFINANCE",
            "KOTAKBANK", "LT", "HCLTECH", "AXISBANK", "ASIANPAINT",
            "MARUTI", "SUNPHARMA", "TITAN", "ULTRACEMCO", "NESTLEIND",
            "WIPRO", "ADANIENT", "ONGC", "NTPC", "POWERGRID",
            "TATATECH", "TATASTEEL", "BAJAJFINSV", "M&M", "TECHM",
            "COALINDIA", "HINDALCO", "INDUSINDBK", "JSWSTEEL", "GRASIM",
            "CIPLA", "DRREDDY", "EICHERMOT", "APOLLOHOSP", "DIVISLAB",
            "HEROMOTOCO", "BRITANNIA", "TATACONSUM", "BAJAJ-AUTO", "ADANIPORTS",
            "BPCL", "SHRIRAMFIN", "LTIM", "SBILIFE", "HDFCLIFE"
        ]
        
        # Filter to only include symbols that exist in Angel Broking
        available_symbols = []
        for symbol in nifty_50_list:
            if symbol in self.instruments:
                available_symbols.append(symbol)
        
        logger.info(f"Found {len(available_symbols)}/50 Nifty symbols in Angel Broking")
        return available_symbols
    
    def get_top_liquid_symbols(self, limit: int = 100) -> List[str]:
        """
        Get top liquid NSE symbols
        Returns most commonly traded symbols
        """
        if not self.loaded:
            self.load()
        
        # Priority list of liquid stocks
        liquid_stocks = [
            "RELIANCE", "TCS", "HDFCBANK", "INFY", "ICICIBANK",
            "HINDUNILVR", "ITC", "SBIN", "BHARTIARTL", "BAJFINANCE",
            "KOTAKBANK", "LT", "HCLTECH", "AXISBANK", "ASIANPAINT",
            "MARUTI", "SUNPHARMA", "TITAN", "ULTRACEMCO", "NESTLEIND",
            "WIPRO", "ADANIENT", "ONGC", "NTPC", "POWERGRID",
            "TATASTEEL", "BAJAJFINSV", "M&M", "TECHM", "COALINDIA",
            "HINDALCO", "INDUSINDBK", "JSWSTEEL", "GRASIM", "CIPLA",
            "DRREDDY", "EICHERMOT", "APOLLOHOSP", "DIVISLAB", "HEROMOTOCO",
            "BRITANNIA", "TATACONSUM", "BAJAJ-AUTO", "ADANIPORTS", "BPCL",
            "SHRIRAMFIN", "LTIM", "SBILIFE", "HDFCLIFE", "TATAPOWER",
            "TATAMOTORS", "VEDL", "SAIL", "BANKBARODA", "PNB",
            "CANBK", "IDEA", "YESBANK", "ZEEL", "RPOWER",
            "SUZLON", "TATACHEM", "TATAELXSI", "TATACOMM", "TATATECH",
            "ADANIGREEN", "ADANIPOWER", "ADANITRANS", "GODREJCP", "GODREJPROP",
            "PIDILITIND", "BERGEPAINT", "INDIGO", "IRCTC", "IRFC",
            "RECLTD", "PFC", "LICHSGFIN", "MUTHOOTFIN", "CHOLAFIN",
            "BAJAJHLDNG", "SIEMENS", "ABB", "BOSCHLTD", "HAVELLS",
            "VOLTAS", "CROMPTON", "DIXON", "WHIRLPOOL", "BLUESTARCO",
            "CUMMINSIND", "THERMAX", "BHEL", "BEL", "HAL"
        ]
        
        # Filter to only include symbols that exist in Angel Broking
        available = []
        for symbol in liquid_stocks:
            if symbol in self.instruments:
                available.append(symbol)
                if len(available) >= limit:
                    break
        
        return available
    
    def search(self, query: str, limit: int = 10) -> list:
        """Search instruments by symbol or name"""
        if not self.loaded:
            self.load()
        
        query = query.upper()
        results = []
        
        for symbol, data in self.instruments.items():
            if query in symbol or query in data.get('name', '').upper():
                results.append(data)
                if len(results) >= limit:
                    break
        
        return results


# Global instance
_cache = InstrumentCache()


def get_symbol_token(symbol: str) -> Optional[str]:
    """Get token for a symbol (convenience function)"""
    return _cache.get_token(symbol)


def get_instrument(symbol: str) -> Optional[Dict]:
    """Get instrument data for a symbol (convenience function)"""
    return _cache.get_instrument(symbol)


def get_all_nse_symbols() -> List[str]:
    """Get all available NSE symbols from Angel Broking"""
    return _cache.get_all_symbols()


def get_nifty_50_symbols() -> List[str]:
    """Get Nifty 50 symbols from Angel Broking"""
    return _cache.get_nifty_50_symbols()


def get_top_liquid_symbols(limit: int = 100) -> List[str]:
    """Get top liquid NSE symbols"""
    return _cache.get_top_liquid_symbols(limit)


def refresh_cache() -> bool:
    """Force refresh the instrument cache"""
    return _cache.download()


def preload_cache():
    """Preload cache on startup"""
    _cache.load()

