# 🔑 How to Get Your TOTP Secret for Angel Broking

## The Problem

The API Secret (UUID: `3df80cc7-8586-482d-a19e-7befb037383e`) is NOT the TOTP secret.

You need a **TOTP Secret Key** (base32 format) to generate 6-digit codes.

## How to Get TOTP Secret

### Option 1: From Angel Broking Website

1. Login to https://smartapi.angelbroking.com/
2. Go to **My Profile** or **API Settings**
3. Look for **TOTP Secret** or **2FA Secret**
4. It will be a long string like: `JBSWY3DPEHPK3PXP` (base32 format)
5. Copy this secret

### Option 2: Generate TOTP from Mobile App

If you're using Google Authenticator or similar:

1. Open your authenticator app
2. Find Angel Broking entry
3. The secret key should be visible when you set it up
4. If not visible, you may need to re-setup 2FA

### Option 3: Re-setup 2FA

1. Login to Angel Broking website
2. Go to Security Settings
3. Disable 2FA
4. Re-enable 2FA
5. When shown QR code, click "Can't scan?" or "Manual entry"
6. Copy the secret key shown
7. This is your TOTP secret!

## What You Need

You need ONE of these:

### Option A: TOTP Secret (Recommended)
```
Format: Base32 string
Example: JBSWY3DPEHPK3PXP
Length: Usually 16-32 characters
Characters: A-Z and 2-7 only
```

### Option B: Current 6-digit TOTP Code
```
Format: 6 digits
Example: 123456
Changes: Every 30 seconds
Note: You'll need to enter it manually each time
```

## How to Use

### If you have TOTP Secret:
```python
# In dashboard, enter:
TOTP Token: JBSWY3DPEHPK3PXP
```

The system will automatically generate 6-digit codes.

### If you only have 6-digit codes:
```python
# In dashboard, enter current code:
TOTP Token: 123456
```

You'll need to re-authenticate every session.

## Testing Your TOTP Secret

Once you have the secret, test it:

```bash
.venv/bin/python3 -c "import pyotp; secret='YOUR_SECRET_HERE'; print(f'Current TOTP: {pyotp.TOTP(secret).now()}')"
```

This should print a 6-digit code that matches your authenticator app.

## Current Situation

Your current credentials:
- ✅ API Key: RxpKLJqx
- ✅ Client Code: C206498
- ✅ Password: 1819
- ❌ TOTP Token: 3df80cc7-8586-482d-a19e-7befb037383e (This is API Secret, not TOTP!)

You need to replace the TOTP Token with either:
1. Your TOTP Secret (base32 string)
2. Current 6-digit code from your authenticator app

## Quick Fix

**Right now, do this:**

1. Open your Google Authenticator (or similar app)
2. Find Angel Broking entry
3. Note the 6-digit code (e.g., 123456)
4. In dashboard, enter that code as TOTP Token
5. Click Connect

**Note:** The code changes every 30 seconds, so be quick!

## Permanent Fix

Get your TOTP secret from Angel Broking settings and use that instead of the 6-digit code. Then you won't need to manually enter codes.

## Where to Find TOTP Secret in Angel Broking

1. Login: https://smartapi.angelbroking.com/
2. Click on your profile/name (top right)
3. Go to "API" or "Settings"
4. Look for "TOTP Secret" or "Authenticator Secret"
5. Copy the base32 string

## Alternative: Use API Secret for Session Token

If you can't get TOTP secret, you can use the API secret to get a session token, but this requires a different authentication flow. Let me know if you want to implement this.

## Summary

**What you have:**
- API Secret: 3df80cc7-8586-482d-a19e-7befb037383e ✅ (for API calls)
- TOTP Secret: ❌ MISSING (for authentication)

**What you need:**
- TOTP Secret (base32 string) OR
- Current 6-digit TOTP code from your authenticator app

**Quick test:**
Open your authenticator app, get the 6-digit code, and try connecting with that!
