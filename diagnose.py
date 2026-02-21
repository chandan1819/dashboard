#!/usr/bin/env python3
"""
Comprehensive diagnostic tool to identify why broker integration isn't working
"""

import sys
import os
from pathlib import Path

print("=" * 70)
print("NSE TRADING ASSISTANT - DIAGNOSTIC TOOL")
print("=" * 70)
print()

# 1. Python Environment
print("1. PYTHON ENVIRONMENT")
print("-" * 70)
print(f"   Python Executable: {sys.executable}")
print(f"   Python Version: {sys.version.split()[0]}")
print(f"   Virtual Env: {'YES' if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix) else 'NO'}")
print()

# 2. Working Directory
print("2. WORKING DIRECTORY")
print("-" * 70)
print(f"   Current Dir: {os.getcwd()}")
print(f"   Script Dir: {Path(__file__).parent}")
print()

# 3. Package Installation Check
print("3. PACKAGE INSTALLATION")
print("-" * 70)

packages_to_check = {
    'smartapi-python': ('SmartApi', 'SmartConnect'),
    'pyotp': ('pyotp', None),
    'logzero': ('logzero', None),
    'python-dotenv': ('dotenv', 'load_dotenv'),
}

all_installed = True
for package_name, (module_name, class_name) in packages_to_check.items():
    try:
        module = __import__(module_name)
        if class_name:
            getattr(module, class_name)
        print(f"   ✅ {package_name:20s} - INSTALLED")
        print(f"      Location: {module.__file__}")
    except ImportError as e:
        print(f"   ❌ {package_name:20s} - NOT INSTALLED")
        print(f"      Error: {e}")
        all_installed = False
    except AttributeError as e:
        print(f"   ⚠️  {package_name:20s} - INSTALLED BUT INCOMPLETE")
        print(f"      Error: {e}")
        all_installed = False
    print()

# 4. App Module Check
print("4. APP MODULE CHECK")
print("-" * 70)

try:
    # Check if app module exists
    app_path = Path('app')
    if app_path.exists():
        print(f"   ✅ app/ directory exists")
    else:
        print(f"   ❌ app/ directory NOT FOUND")
        print(f"      Are you in the right directory?")
        all_installed = False
except Exception as e:
    print(f"   ❌ Error checking app directory: {e}")
    all_installed = False

print()

# 5. Broker Module Import Test
print("5. BROKER MODULE IMPORT TEST")
print("-" * 70)

try:
    from app.brokers.angel_broker import AngelBroker, AngelBrokerConfig, AutoTrader
    print("   ✅ angel_broker module imported successfully")
    print("   ✅ AngelBroker class available")
    print("   ✅ AngelBrokerConfig class available")
    print("   ✅ AutoTrader class available")
except ImportError as e:
    print(f"   ❌ Failed to import angel_broker module")
    print(f"      Error: {e}")
    all_installed = False
except Exception as e:
    print(f"   ❌ Unexpected error importing angel_broker")
    print(f"      Error: {e}")
    all_installed = False

print()

# 6. Routes Module Check
print("6. ROUTES MODULE CHECK")
print("-" * 70)

try:
    from app.api import routes
    broker_available = getattr(routes, 'BROKER_AVAILABLE', None)
    print(f"   BROKER_AVAILABLE flag: {broker_available}")
    
    if broker_available:
        print("   ✅ Broker integration is ENABLED in routes.py")
    else:
        print("   ❌ Broker integration is DISABLED in routes.py")
        print("      This is why you're seeing the error!")
except Exception as e:
    print(f"   ❌ Error checking routes module: {e}")
    all_installed = False

print()

# 7. Final Diagnosis
print("=" * 70)
print("DIAGNOSIS")
print("=" * 70)
print()

if all_installed:
    print("✅ ALL CHECKS PASSED!")
    print()
    print("   All packages are installed correctly.")
    print("   The broker integration should work.")
    print()
    print("   If you're still seeing the error:")
    print("   1. RESTART the server (Ctrl+C, then start again)")
    print("   2. HARD REFRESH the browser (Cmd+Shift+R)")
    print()
else:
    print("❌ ISSUES FOUND!")
    print()
    print("   Some packages are missing or incorrectly installed.")
    print()
    print("   FIX: Run this command:")
    print()
    print("   python3 -m pip install smartapi-python==1.4.8 pyotp==2.9.0 logzero==1.7.0 python-dotenv==1.0.0")
    print()
    print("   Then restart the server and refresh the browser.")
    print()

print("=" * 70)
print()

# 8. Next Steps
print("NEXT STEPS:")
print("-" * 70)
if all_installed:
    print("1. If server is running: Stop it (Ctrl+C)")
    print("2. Start server: python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000")
    print("3. Open browser: http://127.0.0.1:8000/dashboard")
    print("4. Hard refresh: Cmd+Shift+R (Mac) or Ctrl+Shift+R (Windows)")
else:
    print("1. Install missing packages (see command above)")
    print("2. Run this diagnostic again: python3 diagnose.py")
    print("3. Once all checks pass, start the server")

print()
