#!/usr/bin/env python3
"""
Run this to verify if the fix worked
"""

import sys
print("=" * 70)
print("VERIFICATION TEST")
print("=" * 70)
print()

# Test 1: Check Python
print("1. Python Environment:")
print(f"   Executable: {sys.executable}")
print(f"   Version: {sys.version.split()[0]}")
print()

# Test 2: Check packages
print("2. Package Installation:")
all_ok = True

try:
    import pyotp
    print("   ✅ pyotp installed")
except ImportError:
    print("   ❌ pyotp NOT installed")
    all_ok = False

try:
    import logzero
    print("   ✅ logzero installed")
except ImportError:
    print("   ❌ logzero NOT installed")
    all_ok = False

try:
    from SmartApi import SmartConnect
    print("   ✅ smartapi-python installed")
except ImportError:
    print("   ❌ smartapi-python NOT installed")
    all_ok = False

try:
    from dotenv import load_dotenv
    print("   ✅ python-dotenv installed")
except ImportError:
    print("   ❌ python-dotenv NOT installed")
    all_ok = False

print()

# Test 3: Check broker module
print("3. Broker Module:")
try:
    from app.brokers.angel_broker import AngelBroker
    print("   ✅ angel_broker can be imported")
except ImportError as e:
    print(f"   ❌ angel_broker import failed: {e}")
    all_ok = False

print()

# Test 4: Check routes
print("4. Routes Module:")
try:
    from app.api import routes
    broker_available = routes.BROKER_AVAILABLE
    print(f"   BROKER_AVAILABLE = {broker_available}")
    if broker_available:
        print("   ✅ Broker integration is ENABLED")
    else:
        print("   ❌ Broker integration is DISABLED")
        all_ok = False
except Exception as e:
    print(f"   ❌ Error: {e}")
    all_ok = False

print()
print("=" * 70)

if all_ok:
    print("✅ ALL TESTS PASSED!")
    print()
    print("The broker integration should work now.")
    print()
    print("IMPORTANT: You MUST restart the server!")
    print("1. Stop server: Press Ctrl+C")
    print("2. Start server: .venv/bin/python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000")
    print("3. Refresh browser: Press Cmd+Shift+R")
else:
    print("❌ TESTS FAILED!")
    print()
    print("Some packages are still missing.")
    print()
    print("Run this command:")
    print(".venv/bin/pip install smartapi-python==1.4.8 pyotp==2.9.0 logzero==1.7.0 python-dotenv==1.0.0")

print("=" * 70)
