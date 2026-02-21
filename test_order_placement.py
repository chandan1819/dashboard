#!/usr/bin/env python3
"""
Test script to verify order placement with symbol tokens
"""
from app.utils.instrument_cache import get_symbol_token, get_instrument
from app.data.symbols import DEFAULT_NSE_SYMBOLS

print("=" * 60)
print("Testing Symbol Token Lookup for Nifty 50")
print("=" * 60)

print("\nChecking all 50 Nifty symbols:")
print("-" * 60)

missing = []
found = []

for symbol in DEFAULT_NSE_SYMBOLS:
    token = get_symbol_token(symbol)
    instrument = get_instrument(symbol)
    
    if token:
        found.append(symbol)
        print(f"✅ {symbol:15} -> Token: {token:8} | Trading: {instrument['trading_symbol']}")
    else:
        missing.append(symbol)
        print(f"❌ {symbol:15} -> NOT FOUND")

print("\n" + "=" * 60)
print(f"Summary: {len(found)}/{len(DEFAULT_NSE_SYMBOLS)} symbols found")
print("=" * 60)

if missing:
    print(f"\n⚠️  Missing tokens for: {', '.join(missing)}")
else:
    print("\n✅ All Nifty 50 symbols have tokens!")

print("\n" + "=" * 60)
print("Order Placement Test (Dry Run)")
print("=" * 60)

# Test with a sample signal
from app.core.schemas import Signal

test_signal = Signal(
    symbol="RELIANCE",
    strategy="test",
    direction="BUY",
    entry=2500.0,
    stop_loss=2450.0,
    target=2600.0,
    rr=2.0,
    confidence=0.75,
    position_size=10,
    risk_amount=500.0,
    note="Test order"
)

print(f"\nTest Signal: {test_signal.symbol} {test_signal.direction}")
print(f"Entry: ₹{test_signal.entry} | SL: ₹{test_signal.stop_loss} | Target: ₹{test_signal.target}")

token = get_symbol_token(test_signal.symbol)
if token:
    print(f"✅ Symbol token found: {token}")
    print(f"✅ Order can be placed!")
else:
    print(f"❌ Symbol token NOT found - order would fail!")

print("\n" + "=" * 60)
