#!/usr/bin/env python3
"""
Test live broker connection and data fetching
"""
import sys
import json

print("=" * 70)
print("TESTING LIVE BROKER CONNECTION")
print("=" * 70)

from app.brokers.angel_broker import AngelBroker, AngelBrokerConfig

# Your credentials
config = AngelBrokerConfig(
    api_key="RxpKLJqx",
    client_code="C206498",
    password="1819",
    totp_token="3df80cc7-8586-482d-a19e-7befb037383e"
)

print("\n1. Creating broker instance...")
broker = AngelBroker(config)

print("\n2. Authenticating...")
success = broker.authenticate()

if not success:
    print("❌ Authentication failed!")
    sys.exit(1)

print("✅ Authentication successful!")

print("\n" + "=" * 70)
print("3. FETCHING POSITIONS")
print("=" * 70)
positions = broker.get_positions()
print(f"Type: {type(positions)}")
print(f"Data: {json.dumps(positions, indent=2, default=str)[:500]}")

print("\n" + "=" * 70)
print("4. FETCHING ORDER BOOK")
print("=" * 70)
orders = broker.get_order_book()
print(f"Type: {type(orders)}")
if orders:
    print(f"Count: {len(orders) if isinstance(orders, list) else 'N/A'}")
    if isinstance(orders, list) and len(orders) > 0:
        print(f"First order: {json.dumps(orders[0], indent=2, default=str)[:300]}")
    else:
        print("No orders found")
else:
    print("❌ No orders returned")

print("\n" + "=" * 70)
print("5. FETCHING FUNDS")
print("=" * 70)
funds = broker.get_funds()
print(f"Type: {type(funds)}")
print(f"Data: {json.dumps(funds, indent=2, default=str)[:500]}")

print("\n" + "=" * 70)
print("SUMMARY")
print("=" * 70)
print(f"✅ Authentication: Working")
print(f"{'✅' if positions else '❌'} Positions: {'Working' if positions else 'Not working'}")
print(f"{'✅' if orders else '❌'} Orders: {'Working' if orders else 'Not working'}")
print(f"{'✅' if funds else '❌'} Funds: {'Working' if funds else 'Not working'}")

print("\n" + "=" * 70)
print("Now test in browser:")
print("1. Open http://localhost:8000/dashboard")
print("2. Connect to broker")
print("3. Check browser console (F12) for errors")
print("=" * 70)
