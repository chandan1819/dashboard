# 🔑 How to Get Your TOTP Secret

## The Problem

Your authentication is failing with error: **"Invalid totp" (AB1050)**

This means the TOTP secret `RxpKLJqx` is incorrect.

## What is TOTP Secret?

TOTP (Time-based One-Time Password) secret is a long string that looks like:
- `JBSWY3DPEHPK3PXP`
- `MFRGGZDFMZTWQ2LK`
- `GEZDGNBVGY3TQOJQ`

It's usually **16-32 characters** long and contains only uppercase letters and numbers 2-7.

## How to Get the Correct TOTP Secret:

### Method 1: Angel Broking Mobile App (Recommended)

1. **Open Angel Broking Mobile App**
2. **Go to Settings** (gear icon)
3. **Find "Security" or "2FA" or "TOTP" section**
4. **Enable TOTP** (if not already enabled)
5. **You'll see a QR code**
6. **Below or near the QR code, there's a text string**
7. **Copy that ENTIRE string** - that's your TOTP secret!

Example of what you're looking for:
```
Setup Key: JBSWY3DPEHPK3PXP
```

### Method 2: Scan QR Code

If you only see a QR code:

1. Take a screenshot of the QR code
2. Use a QR code reader app
3. The decoded text will contain your TOTP secret
4. Look for a string like: `otpauth://totp/...?secret=JBSWY3DPEHPK3PXP`
5. The part after `secret=` is your TOTP secret

### Method 3: Contact Angel Broking Support

If you can't find it:

1. Call: **1800 209 9191**
2. Ask them to help you get your TOTP secret key
3. They can reset it for you

## What NOT to Use:

❌ **Don't use the 6-digit code** (like 321981)  
❌ **Don't use your password**  
❌ **Don't use your client code**  

✅ **Use the SECRET KEY** (like JBSWY3DPEHPK3PXP)

## Your Current Credentials:

Based on what you provided:
- ✅ API Key: `new09Trading` - Looks correct
- ✅ Client Code: `C206498` - Looks correct
- ✅ Password: `1819` - Looks correct
- ❌ TOTP Secret: `RxpKLJqx` - **TOO SHORT! This is wrong**

The TOTP secret should be much longer (16-32 characters).

## Once You Have the Correct TOTP Secret:

### Option 1: Use Dashboard

1. Open: http://127.0.0.1:8000/dashboard
2. Click "Connect Broker"
3. Enter:
   - API Key: `new09Trading`
   - Client Code: `C206498`
   - Password: `1819`
   - TOTP Token: `[YOUR_CORRECT_SECRET_HERE]`
4. Click "Connect"

### Option 2: Test with Script

```bash
# Edit test_auth.py
nano test_auth.py

# Change TOTP_SECRET to your correct secret
TOTP_SECRET = "YOUR_CORRECT_SECRET_HERE"

# Run test
.venv/bin/python3 test_auth.py
```

## Example of Correct vs Wrong:

### ❌ Wrong (Too Short):
```
RxpKLJqx
```

### ✅ Correct (Proper Length):
```
JBSWY3DPEHPK3PXP
MFRGGZDFMZTWQ2LK
GEZDGNBVGY3TQOJQ
```

## Common Mistakes:

1. **Using the 6-digit code** - This changes every 30 seconds
2. **Using a password** - TOTP secret is different
3. **Copying only part of the secret** - Copy the entire string
4. **Including spaces** - Remove any spaces

## How to Verify You Have the Right Secret:

The TOTP secret should:
- ✅ Be 16-32 characters long
- ✅ Contain only uppercase letters (A-Z)
- ✅ Contain only numbers 2-7
- ✅ No spaces, no special characters
- ✅ Look like: `JBSWY3DPEHPK3PXP`

## Next Steps:

1. **Get the correct TOTP secret** from Angel Broking app
2. **Test it** using test_auth.py
3. **Once it works**, use the dashboard to connect
4. **Start trading!**

---

**The issue is just the TOTP secret. Everything else is correct!** 🔑
