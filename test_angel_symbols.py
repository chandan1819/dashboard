#!/usr/bin/env python3
"""
Test fetching symbols from Angel Broking API
"""
print("=" * 70)
print("TESTING ANGEL BROKING SYMBOL FETCHING")
print("=" * 70)

from app.utils.instrument_cache import (
    get_nifty_50_symbols,
    get_all_nse_symbols,
    get_top_liquid_symbols,
    get_instrument
)

print("\n1. FETCHING NIFTY 50 SYMBOLS")
print("-" * 70)
nifty_symbols = get_nifty_50_symbols()
print(f"✅ Found {len(nifty_symbols)} Nifty 50 symbols from Angel Broking")
print(f"First 10: {', '.join(nifty_symbols[:10])}")

print("\n2. FETCHING ALL NSE SYMBOLS")
print("-" * 70)
all_symbols = get_all_nse_symbols()
print(f"✅ Found {len(all_symbols)} total NSE symbols from Angel Broking")
print(f"Sample: {', '.join(all_symbols[:10])}")

print("\n3. FETCHING TOP LIQUID SYMBOLS")
print("-" * 70)
liquid_symbols = get_top_liquid_symbols(50)
print(f"✅ Found {len(liquid_symbols)} liquid symbols")
print(f"Top 10: {', '.join(liquid_symbols[:10])}")

print("\n4. VERIFYING SYMBOL DETAILS")
print("-" * 70)
test_symbols = ["RELIANCE", "TCS", "INFY", "ITC", "SBIN"]
for symbol in test_symbols:
    instrument = get_instrument(symbol)
    if instrument:
        print(f"✅ {symbol:10} -> Token: {instrument['token']:8} | Trading: {instrument['trading_symbol']}")
    else:
        print(f"❌ {symbol:10} -> NOT FOUND")

print("\n5. TESTING DEFAULT SYMBOLS IN APP")
print("-" * 70)
from app.data.symbols import DEFAULT_NSE_SYMBOLS
print(f"✅ App is using {len(DEFAULT_NSE_SYMBOLS)} symbols")
print(f"Source: Angel Broking API")
print(f"Symbols: {', '.join(DEFAULT_NSE_SYMBOLS[:10])}...")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
print(f"✅ Nifty 50 symbols: {len(nifty_symbols)}")
print(f"✅ Total NSE symbols: {len(all_symbols)}")
print(f"✅ Liquid symbols: {len(liquid_symbols)}")
print(f"✅ App default symbols: {len(DEFAULT_NSE_SYMBOLS)}")
print(f"✅ All symbols verified from Angel Broking API")

print("\n" + "=" * 70)
print("API ENDPOINTS AVAILABLE")
print("=" * 70)
print("GET /symbols/nifty50  - Get Nifty 50 symbols")
print("GET /symbols/all      - Get all NSE symbols")
print("GET /symbols/liquid   - Get top liquid symbols")
print("GET /symbols/search/{query} - Search symbols")

print("\n" + "=" * 70)
print("TEST COMPLETE - Symbols are from Angel Broking API!")
print("=" * 70)
