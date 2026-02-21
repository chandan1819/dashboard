#!/usr/bin/env python3
"""Install broker packages using pip"""

import subprocess
import sys

packages = [
    'smartapi-python==1.4.8',
    'pyotp==2.9.0',
    'logzero==1.7.0',
    'python-dotenv==1.0.0'
]

print("Installing broker packages...")
print("=" * 60)

for package in packages:
    print(f"\nInstalling {package}...")
    try:
        subprocess.check_call([
            sys.executable, '-m', 'pip', 'install', package, '--quiet'
        ])
        print(f"✅ {package} installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install {package}: {e}")

print("\n" + "=" * 60)
print("Installation complete!")
print("\nVerifying installation...")

# Verify
try:
    import pyotp
    print("✅ pyotp")
except ImportError:
    print("❌ pyotp")

try:
    import logzero
    print("✅ logzero")
except ImportError:
    print("❌ logzero")

try:
    from SmartApi import SmartConnect
    print("✅ smartapi-python")
except ImportError:
    print("❌ smartapi-python")

try:
    from dotenv import load_dotenv
    print("✅ python-dotenv")
except ImportError:
    print("❌ python-dotenv")

print("\nNow restart the server!")
