#!/usr/bin/env python3
"""
Test authentication with 6-digit TOTP code
"""
import sys

print("=" * 70)
print("ANGEL BROKING AUTHENTICATION TEST")
print("=" * 70)

# Get TOTP code from user
print("\n📱 Open your Google Authenticator app")
print("🔍 Find 'Angel Broking' or 'Angel One' entry")
print("👀 Look at the 6-digit code\n")

totp_code = input("Enter the 6-digit TOTP code: ").strip()

if len(totp_code) != 6 or not totp_code.isdigit():
    print("❌ Invalid code! Must be exactly 6 digits.")
    sys.exit(1)

print(f"\n✅ Using TOTP code: {totp_code}")
print("\nAttempting authentication...")

from app.brokers.angel_broker import AngelBroker, AngelBrokerConfig

config = AngelBrokerConfig(
    api_key="RxpKLJqx",
    client_code="C206498",
    password="1819",
    totp_token=totp_code  # Use the 6-digit code directly
)

broker = AngelBroker(config)
success = broker.authenticate()

if success:
    print("\n" + "=" * 70)
    print("✅ AUTHENTICATION SUCCESSFUL!")
    print("=" * 70)
    
    # Test fetching data
    print("\nFetching broker data...")
    
    profile = broker.get_profile()
    if profile:
        print(f"✅ Profile: {profile.get('name', 'N/A')}")
    
    positions = broker.get_positions()
    if positions:
        print(f"✅ Positions: Retrieved")
    
    orders = broker.get_order_book()
    if orders:
        print(f"✅ Orders: {len(orders) if isinstance(orders, list) else 'Retrieved'}")
    
    funds = broker.get_funds()
    if funds:
        print(f"✅ Funds: Retrieved")
    
    print("\n" + "=" * 70)
    print("NOW USE THIS CODE IN THE DASHBOARD:")
    print("=" * 70)
    print(f"TOTP Token: {totp_code}")
    print("\n⚠️  Note: This code expires in 30 seconds!")
    print("If it doesn't work, get a fresh code from your app.")
    print("=" * 70)
    
else:
    print("\n" + "=" * 70)
    print("❌ AUTHENTICATION FAILED")
    print("=" * 70)
    print("\nPossible reasons:")
    print("1. TOTP code expired (they change every 30 seconds)")
    print("2. Wrong code entered")
    print("3. Time sync issue between your device and server")
    print("\nTry again with a fresh code!")
