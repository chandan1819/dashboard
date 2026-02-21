#!/usr/bin/env python3
"""Test Angel Broking authentication with your credentials"""

import pyotp
from SmartApi import SmartConnect

# Your credentials
API_KEY = "RxpKLJqx"
CLIENT_CODE = "C206498"
PASSWORD = "1819"
TOTP_SECRET = "3df80cc7-8586-482d-a19e-7befb037383e"

print("Testing Angel Broking Authentication...")
print("=" * 60)
print(f"API Key: {API_KEY}")
print(f"Client Code: {CLIENT_CODE}")
print(f"Password: {PASSWORD}")
print(f"TOTP Secret: {TOTP_SECRET}")
print("=" * 60)

try:
    # Initialize SmartConnect
    print("\n1. Initializing SmartConnect...")
    smart_api = SmartConnect(api_key=API_KEY)
    print("   ✅ SmartConnect initialized")
    
    # Generate TOTP
    print("\n2. Generating TOTP...")
    totp = pyotp.TOTP(TOTP_SECRET).now()
    print(f"   Generated TOTP: {totp}")
    
    # Generate session
    print("\n3. Attempting authentication...")
    data = smart_api.generateSession(CLIENT_CODE, PASSWORD, totp)
    
    print("\n4. Response from Angel Broking:")
    print(f"   Status: {data.get('status')}")
    print(f"   Message: {data.get('message')}")
    
    if data.get('status') == True:
        print("\n✅ SUCCESS! Authentication worked!")
        print(f"   JWT Token: {data['data']['jwtToken'][:50]}...")
        print(f"   Refresh Token: {data['data']['refreshToken'][:50]}...")
    else:
        print("\n❌ FAILED! Angel Broking rejected the credentials")
        print(f"   Full response: {data}")
        
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print(f"   Type: {type(e).__name__}")
    import traceback
    print("\nFull traceback:")
    traceback.print_exc()

print("\n" + "=" * 60)
