#!/usr/bin/env python3
"""
Test script to verify broker data endpoints
"""
import sys

print("=" * 60)
print("Testing Broker Data Endpoints")
print("=" * 60)

# Test imports
try:
    from app.brokers.angel_broker import AngelBroker, AngelBrokerConfig
    print("✅ Broker imports successful")
except Exception as e:
    print(f"❌ Import failed: {e}")
    sys.exit(1)

# Test configuration
print("\n" + "=" * 60)
print("Broker Configuration")
print("=" * 60)

config = AngelBrokerConfig(
    api_key="RxpKLJqx",
    client_code="C206498",
    password="1819",
    totp_token="3df80cc7-8586-482d-a19e-7befb037383e"
)

print(f"API Key: {config.api_key}")
print(f"Client Code: {config.client_code}")
print("✅ Configuration created")

# Test authentication
print("\n" + "=" * 60)
print("Testing Authentication")
print("=" * 60)

broker = AngelBroker(config)
print("Attempting to authenticate...")

success = broker.authenticate()

if success:
    print("✅ Authentication successful!")
    
    # Test get profile
    print("\n" + "=" * 60)
    print("Testing Get Profile")
    print("=" * 60)
    profile = broker.get_profile()
    if profile:
        print(f"✅ Profile retrieved")
        print(f"   Name: {profile.get('name', 'N/A')}")
        print(f"   Client Code: {profile.get('clientcode', 'N/A')}")
    else:
        print("⚠️  Profile not available")
    
    # Test get positions
    print("\n" + "=" * 60)
    print("Testing Get Positions")
    print("=" * 60)
    positions = broker.get_positions()
    if positions:
        print(f"✅ Positions retrieved")
        if isinstance(positions, list):
            print(f"   Total positions: {len(positions)}")
        elif isinstance(positions, dict):
            print(f"   Position data: {list(positions.keys())}")
    else:
        print("⚠️  No positions or error")
    
    # Test get orders
    print("\n" + "=" * 60)
    print("Testing Get Order Book")
    print("=" * 60)
    orders = broker.get_order_book()
    if orders:
        print(f"✅ Orders retrieved")
        print(f"   Total orders: {len(orders) if isinstance(orders, list) else 'N/A'}")
        if isinstance(orders, list) and len(orders) > 0:
            print(f"   Latest order: {orders[0].get('tradingsymbol', 'N/A')}")
    else:
        print("⚠️  No orders or error")
    
    # Test get funds
    print("\n" + "=" * 60)
    print("Testing Get Funds")
    print("=" * 60)
    funds = broker.get_funds()
    if funds:
        print(f"✅ Funds retrieved")
        if isinstance(funds, dict):
            available = funds.get('availablecash', funds.get('net', 'N/A'))
            print(f"   Available cash: ₹{available}")
    else:
        print("⚠️  Funds not available")
    
    # Logout
    print("\n" + "=" * 60)
    print("Logging out...")
    print("=" * 60)
    broker.logout()
    print("✅ Logged out")
    
else:
    print("❌ Authentication failed")
    print("   Check your credentials and try again")

print("\n" + "=" * 60)
print("Test Complete")
print("=" * 60)
