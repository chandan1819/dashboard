# ✅ Your Correct Credentials

Based on what you provided, here's what we have:

## What You Have:

1. **API Key**: `RxpKLJqx` ✅
2. **API Secret**: `3df80cc7-8586-482d-a19e-7befb037383e` ✅
3. **Client ID**: `C206498` ✅
4. **PIN**: `1819` ✅
5. **TOTP Secret**: ❌ **STILL MISSING!**

## The Problem:

The UUID `3df80cc7-8586-482d-a19e-7befb037383e` is your **API Secret**, NOT your **TOTP Secret**.

Angel Broking requires BOTH:
- API Key + API Secret (for API access)
- TOTP Secret (for 2-factor authentication)

## What is TOTP Secret?

TOTP (Time-based One-Time Password) is a separate security feature. You need to:

1. **Enable TOTP in Angel Broking Mobile App**
2. **Get the TOTP Secret Key**

The TOTP secret looks like:
- `JBSWY3DPEHPK3PXP`
- `MFRGGZDFMZTWQ2LK`
- Base32 encoded (only letters A-Z and numbers 2-7)
- 16-32 characters long

## How to Get TOTP Secret:

### Step 1: Open Angel Broking Mobile App

### Step 2: Enable TOTP
1. Go to **Settings** or **Profile**
2. Find **Security** section
3. Look for **"TOTP"** or **"2-Factor Authentication"** or **"Authenticator"**
4. Click **"Enable TOTP"** or **"Setup Authenticator"**

### Step 3: Get the Secret
When you enable TOTP, you'll see:
- A QR code
- Below it, a text that says **"Can't scan? Enter this key manually"**
- That key is your TOTP secret!

Example:
```
Setup Key: JBSWY3DPEHPK3PXP
```

### Step 4: Save It
Copy that key - that's your TOTP secret!

## Alternative: If You Already Have TOTP Enabled

If TOTP is already enabled on your account:

### Option 1: Disable and Re-enable
1. Go to Settings → Security
2. Disable TOTP
3. Re-enable TOTP
4. Copy the new secret key

### Option 2: Contact Support
Call Angel Broking: **1800 209 9191**
Ask them to help you get your TOTP secret

## Once You Have the TOTP Secret:

### Test It:

Edit `test_auth.py`:
```python
API_KEY = "RxpKLJqx"
CLIENT_CODE = "C206498"
PASSWORD = "1819"
TOTP_SECRET = "YOUR_TOTP_SECRET_HERE"  # The one from mobile app
```

Run:
```bash
.venv/bin/python3 test_auth.py
```

If it says "✅ SUCCESS!", you're good!

### Use Dashboard:

1. Open: http://127.0.0.1:8000/dashboard
2. Click "Connect Broker"
3. Enter:
   - API Key: `RxpKLJqx`
   - Client Code: `C206498`
   - Password: `1819`
   - TOTP Token: `[YOUR_TOTP_SECRET]`
4. Click "Connect"

## Summary:

You have:
- ✅ API Key: `RxpKLJqx`
- ✅ API Secret: `3df80cc7-8586-482d-a19e-7befb037383e` (not needed for this auth)
- ✅ Client ID: `C206498`
- ✅ PIN: `1819`
- ❌ TOTP Secret: **NEED TO GET FROM MOBILE APP**

## What TOTP Secret Looks Like:

### ❌ NOT This (API Secret):
```
3df80cc7-8586-482d-a19e-7befb037383e
```

### ✅ Should Look Like This:
```
JBSWY3DPEHPK3PXP
MFRGGZDFMZTWQ2LK
GEZDGNBVGY3TQOJQ
```

## Why You Need TOTP:

Angel Broking requires 2-factor authentication for security. The TOTP generates a 6-digit code that changes every 30 seconds. The system needs the TOTP secret to generate these codes automatically.

## Next Steps:

1. **Open Angel Broking mobile app**
2. **Enable TOTP** (if not enabled)
3. **Copy the TOTP secret key**
4. **Test with test_auth.py**
5. **Use dashboard to connect**

---

**You're almost there! Just need the TOTP secret from the mobile app.** 🔑
