# 🔐 Official Angel One Authentication Guide

Based on the official Angel One SmartAPI Python documentation:
https://github.com/angel-one/smartapi-python

## Required Credentials:

According to the official documentation, you need:

1. **API Key** - Your API key from Angel One
2. **Username** - Your client code
3. **PIN** - Your trading PIN
4. **QR Value** - The TOTP secret from QR code

## Your Credentials:

Based on what you provided:
- ✅ API Key: `RxpKLJqx`
- ✅ Username (Client Code): `C206498`
- ✅ PIN: `1819`
- ❌ QR Value (TOTP Secret): **STILL NEEDED**

The UUID `3df80cc7-8586-482d-a19e-7befb037383e` is NOT the QR value.

## Official Example from Angel One:

```python
from SmartApi import SmartConnect
import pyotp
from logzero import logger

api_key = 'Your Api Key'
username = 'Your client code'
pwd = 'Your pin'
smartApi = SmartConnect(api_key)

try:
    token = "Your QR value"  # <-- THIS IS WHAT YOU NEED!
    totp = pyotp.TOTP(token).now()
except Exception as e:
    logger.error("Invalid Token: The provided token is not valid.")
    raise e

data = smartApi.generateSession(username, pwd, totp)
```

## How to Get the QR Value:

### Step 1: Enable TOTP on Angel One

1. Go to https://smartapi.angelone.in/
2. Login with your credentials
3. Go to "Enable TOTP" section
4. You'll see a QR code

### Step 2: Get the Secret Key

Below the QR code, you'll see text that says:
**"Can't scan? Enter this key manually"**

That key is your QR value / TOTP secret!

Example: `JBSWY3DPEHPK3PXP`

### Step 3: Test It

Once you have the QR value, test it:

```bash
# Edit test_auth.py
nano test_auth.py

# Change line 9:
TOTP_SECRET = "YOUR_QR_VALUE_HERE"

# Run test:
.venv/bin/python3 test_auth.py
```

## What the QR Value Looks Like:

### ❌ NOT This (API Secret):
```
3df80cc7-8586-482d-a19e-7befb037383e
```

### ✅ Should Look Like This (QR Value):
```
JBSWY3DPEHPK3PXP
MFRGGZDFMZTWQ2LK
GEZDGNBVGY3TQOJQ
```

- Base32 encoded
- Only uppercase letters A-Z
- Only numbers 2-7
- 16-32 characters long
- No dashes, no special characters

## Why You Need It:

According to Angel One's official documentation:

> "The QR value is used to generate TOTP (Time-based One-Time Password) for authentication. This is a security requirement and cannot be bypassed."

## Alternative: Contact Angel One Support

If you can't find the QR value:

1. **Call**: 1800 209 9191
2. **Email**: smartapisupport@angelone.in
3. **Forum**: https://smartapi.angelone.in/smartapi/forum

Ask them:
- "How do I get my TOTP secret / QR value for SmartAPI?"
- "I need to enable TOTP for API trading"

## Once You Have the QR Value:

### Test Authentication:

```python
from SmartApi import SmartConnect
import pyotp

api_key = "RxpKLJqx"
username = "C206498"
pwd = "1819"
token = "YOUR_QR_VALUE_HERE"  # Get this from Angel One

smartApi = SmartConnect(api_key)
totp = pyotp.TOTP(token).now()
data = smartApi.generateSession(username, pwd, totp)

if data['status']:
    print("✅ SUCCESS!")
else:
    print(f"❌ FAILED: {data}")
```

### Use Dashboard:

1. Open: http://127.0.0.1:8000/dashboard
2. Click "Connect Broker"
3. Enter:
   - API Key: `RxpKLJqx`
   - Client Code: `C206498`
   - Password: `1819`
   - TOTP Token: `[YOUR_QR_VALUE]`
4. Click "Connect"

## Summary:

According to the official Angel One documentation:

✅ You have: API Key, Client Code, PIN  
❌ You need: QR Value (TOTP Secret)  

The QR value is mandatory for authentication and cannot be bypassed.

Get it from: https://smartapi.angelone.in/ → Enable TOTP

---

**Reference**: https://github.com/angel-one/smartapi-python
