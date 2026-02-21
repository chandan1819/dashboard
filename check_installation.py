#!/usr/bin/env python3
"""Check if broker packages are installed"""

import sys
print(f"Python executable: {sys.executable}")
print(f"Python version: {sys.version}")
print("\nChecking broker packages:")

packages = {
    'smartapi': 'smartapi-python',
    'pyotp': 'pyotp',
    'logzero': 'logzero',
    'dotenv': 'python-dotenv'
}

for module, package in packages.items():
    try:
        __import__(module)
        print(f"✅ {package} - INSTALLED")
    except ImportError:
        print(f"❌ {package} - NOT INSTALLED")

print("\n" + "="*50)
print("If any packages show ❌, run:")
print("pip install smartapi-python pyotp logzero python-dotenv")
