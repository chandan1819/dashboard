#!/usr/bin/env python3
"""Test if server starts correctly"""
import sys

try:
    print("Testing imports...")
    from app.main import app
    from app.api.routes import router
    print("✅ Imports successful")
    
    print("\nTesting routes...")
    routes = [route.path for route in app.routes]
    print(f"✅ Found {len(routes)} routes:")
    for route in routes:
        print(f"   - {route}")
    
    if "/dashboard" in routes:
        print("\n✅ Dashboard route found!")
    else:
        print("\n❌ Dashboard route NOT found!")
    
    print("\n✅ Server should start successfully!")
    print("\nTo start server, run:")
    print("  uvicorn app.main:app --reload --host 0.0.0.0 --port 8000")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
