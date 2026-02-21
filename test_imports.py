#!/usr/bin/env python3
"""Test if broker packages can be imported"""

import sys
print(f"Python: {sys.executable}")
print(f"Version: {sys.version}\n")

print("Testing imports...")
print("-" * 50)

# Test 1: pyotp
try:
    import pyotp
    print("✅ pyotp imported successfully")
    print(f"   Location: {pyotp.__file__}")
except ImportError as e:
    print(f"❌ pyotp import failed: {e}")

# Test 2: logzero
try:
    import logzero
    print("✅ logzero imported successfully")
    print(f"   Location: {logzero.__file__}")
except ImportError as e:
    print(f"❌ logzero import failed: {e}")

# Test 3: SmartApi
try:
    from SmartApi import SmartConnect
    print("✅ SmartApi imported successfully")
    print(f"   Location: {SmartConnect.__module__}")
except ImportError as e:
    print(f"❌ SmartApi import failed: {e}")

# Test 4: python-dotenv
try:
    from dotenv import load_dotenv
    print("✅ python-dotenv imported successfully")
    import dotenv
    print(f"   Location: {dotenv.__file__}")
except ImportError as e:
    print(f"❌ python-dotenv import failed: {e}")

print("-" * 50)

# Test 5: Try importing angel_broker
print("\nTesting angel_broker module...")
try:
    from app.brokers.angel_broker import AngelBroker
    print("✅ angel_broker imported successfully")
    print("   BROKER_AVAILABLE should be True")
except ImportError as e:
    print(f"❌ angel_broker import failed: {e}")
    print("   BROKER_AVAILABLE will be False")

print("\n" + "=" * 50)
print("DIAGNOSIS:")
print("=" * 50)

all_ok = True
for module in ['pyotp', 'logzero', 'dotenv']:
    try:
        __import__(module)
    except ImportError:
        all_ok = False
        break

try:
    from SmartApi import SmartConnect
except ImportError:
    all_ok = False

if all_ok:
    print("✅ All packages are installed correctly!")
    print("   If you still see the error, restart the server.")
else:
    print("❌ Some packages are missing!")
    print("\nRun this command to install:")
    print("   pip install smartapi-python pyotp logzero python-dotenv")
    print("\nOr run:")
    print("   bash install_and_check.sh")
