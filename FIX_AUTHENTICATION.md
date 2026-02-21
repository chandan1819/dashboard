# 🔧 Fix Authentication Issue

## The Problem

The broker order book isn't showing because authentication is failing.

**Error:** "Invalid totp"

**Reason:** You're using the API Secret (UUID: `3df80cc7-8586-482d-a19e-7befb037383e`) as the TOTP token, but that's not correct.

## The Solution

You need to use the **6-digit TOTP code** from your authenticator app.

## Step-by-Step Fix

### Step 1: Get Your TOTP Code

1. Open your **Google Authenticator** app (or Authy, Microsoft Authenticator, etc.)
2. Find the **Angel Broking** or **Angel One** entry
3. You'll see a 6-digit code like: `123456`
4. This code changes every 30 seconds

### Step 2: Test Authentication

Run this test script:

```bash
.venv/bin/python3 test_with_totp_code.py
```

When prompted, enter the 6-digit code from your app.

If it says "✅ AUTHENTICATION SUCCESSFUL", you're good to go!

### Step 3: Use in Dashboard

1. Open http://localhost:8000/dashboard
2. Click "🔐 Connect Broker"
3. Enter:
   - API Key: `RxpKLJqx`
   - Client Code: `C206498`
   - Password: `1819`
   - **TOTP Token: `123456`** ← Use the 6-digit code from your app
4. Click "Connect"

### Step 4: Verify

Once connected, you should see:
- ✅ Green "Connected" status
- ✅ Broker data section appears
- ✅ Positions table (if you have positions)
- ✅ Order book (if you have orders)
- ✅ Funds summary

## Important Notes

### TOTP Code vs API Secret

| Type | Format | Example | Use |
|------|--------|---------|-----|
| **TOTP Code** | 6 digits | `123456` | For authentication |
| **API Secret** | UUID | `3df80cc7-...` | For API calls (not auth) |

### TOTP Code Expiry

- ⏱️ Changes every 30 seconds
- ⚠️ Must enter quickly
- 🔄 Get fresh code if it fails

### Why Order Book Wasn't Showing

```
Authentication Failed
    ↓
Broker not connected
    ↓
Broker data section hidden
    ↓
No order book displayed
```

## Troubleshooting

### "Invalid totp" Error

**Cause:** Code expired or wrong code

**Fix:** Get a fresh 6-digit code from your authenticator app and try again

### "Authentication failed" Error

**Possible causes:**
1. TOTP code expired (wait for new code)
2. Wrong code entered (double-check the digits)
3. Time sync issue (check your device time)

**Fix:** Try with a fresh code

### Order Book Still Not Showing

After successful authentication:

1. Check browser console (F12) for errors
2. Look for "Connected" status (green dot)
3. Scroll down to see broker data section
4. Click "🔄 Refresh" button

### No Positions/Orders Showing

This is normal if:
- You haven't placed any orders today
- You don't have any open positions
- Market is closed

## Alternative: Get TOTP Secret

If you want to avoid entering the 6-digit code every time, you can get your TOTP secret:

### From Angel Broking Website

1. Login to https://smartapi.angelbroking.com/
2. Go to **Settings** or **API**
3. Look for **TOTP Secret** or **Authenticator Secret**
4. Copy the base32 string (e.g., `JBSWY3DPEHPK3PXP`)
5. Use this in the dashboard instead of the 6-digit code

### Test TOTP Secret

```bash
.venv/bin/python3 -c "import pyotp; secret='YOUR_SECRET_HERE'; print(pyotp.TOTP(secret).now())"
```

This should print a 6-digit code that matches your authenticator app.

## Quick Reference

### Your Credentials

```
API Key: RxpKLJqx
Client Code: C206498
Password: 1819
TOTP Token: [6-digit code from authenticator app]
```

### Test Command

```bash
.venv/bin/python3 test_with_totp_code.py
```

### Dashboard URL

```
http://localhost:8000/dashboard
```

## What Happens After Successful Auth

```
Enter 6-digit TOTP code
    ↓
Authentication successful
    ↓
Broker connected (green dot)
    ↓
Broker data section appears
    ↓
Fetches positions, orders, funds
    ↓
Displays in dashboard
    ↓
✅ Order book visible!
```

## Summary

1. ❌ Don't use API Secret (UUID) for TOTP
2. ✅ Use 6-digit code from authenticator app
3. ⏱️ Code changes every 30 seconds
4. 🔄 Get fresh code if authentication fails
5. ✅ After successful auth, order book will appear

## Next Steps

1. Run: `./start_trading_server.sh`
2. Open: http://localhost:8000/dashboard
3. Get 6-digit code from authenticator app
4. Connect with that code
5. See your order book! 📊

---

**Need help?** Check `GET_TOTP_SECRET_NOW.md` for more details on getting your TOTP secret.
