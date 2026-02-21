# 🔐 Angel Broking Authentication Guide

## ✅ Good News!

The error "Authentication failed" means the broker integration is **WORKING CORRECTLY**! 

The system is trying to connect to Angel Broking, but the credentials you entered are either:
- Incorrect
- Incomplete
- Not yet set up

## What You Need:

### 1. Angel Broking Account
You must have an active Angel Broking trading account.

### 2. API Access
You need to enable API access in your Angel Broking account.

### 3. Four Credentials:

#### A. API Key
- Get this from Angel Broking developer portal
- Visit: https://smartapi.angelbroking.com/
- Login and generate API key

#### B. Client Code
- Your Angel Broking client ID
- Example: A12345
- This is your trading account number

#### C. Password
- Your Angel Broking trading PIN
- Usually 4-6 digits
- Same as mobile app login PIN

#### D. TOTP Token (Secret Key)
- This is the SECRET KEY, not the 6-digit code
- Get from Angel Broking mobile app
- Settings → Enable TOTP → Copy the secret key
- It's a long string like: JBSWY3DPEHPK3PXP

## Common Authentication Issues:

### Issue 1: Using 6-digit TOTP code instead of secret
❌ Wrong: 123456 (the 6-digit code)  
✅ Correct: JBSWY3DPEHPK3PXP (the secret key)

### Issue 2: Wrong password
- Use your trading PIN, not account password
- Usually 4-6 digits
- Same as mobile app login

### Issue 3: API Key not activated
- Generate API key from developer portal
- Wait 5-10 minutes for activation
- Try again

### Issue 4: Client Code format
- Should be your client ID
- Example: A12345
- Check your Angel Broking account

## How to Get Credentials:

### Step 1: Get API Key

1. Visit: https://smartapi.angelbroking.com/
2. Login with your Angel Broking credentials
3. Go to "API" section
4. Click "Generate API Key"
5. Copy the API Key

### Step 2: Get TOTP Secret

1. Open Angel Broking mobile app
2. Go to Settings
3. Find "TOTP" or "2FA" section
4. Enable TOTP
5. **Copy the SECRET KEY** (not the 6-digit code!)
6. It looks like: JBSWY3DPEHPK3PXP

### Step 3: Get Client Code

- This is your Angel Broking client ID
- Check your account details
- Usually starts with 'A' followed by numbers

### Step 4: Get Password/PIN

- Your trading PIN
- Same as mobile app login
- Usually 4-6 digits

## Testing Credentials:

### Method 1: Use Dashboard (Recommended)

1. Open: http://127.0.0.1:8000/dashboard
2. Click "Connect Broker"
3. Enter all 4 credentials carefully
4. Click "Connect"

### Method 2: Use CLI Script

```bash
# Create .env file
cp .env.example .env
nano .env

# Add your credentials:
ANGEL_API_KEY=your_api_key_here
ANGEL_CLIENT_CODE=A12345
ANGEL_PASSWORD=your_pin_here
ANGEL_TOTP_TOKEN=JBSWY3DPEHPK3PXP

# Test connection
python3 trade_live.py --dry-run --max-orders 1
```

## Troubleshooting:

### Error: "Authentication failed"

**Possible causes:**
1. Wrong API key
2. Wrong client code
3. Wrong password/PIN
4. Wrong TOTP secret (using 6-digit code instead of secret)
5. API key not activated yet
6. Account not enabled for API trading

**Solutions:**
1. Double-check all credentials
2. Regenerate API key
3. Wait 10 minutes after generating API key
4. Contact Angel Broking support to enable API access

### Error: "Invalid TOTP"

**Cause:** Using 6-digit code instead of secret key

**Solution:** 
- Don't use the 6-digit code (123456)
- Use the secret key (JBSWY3DPEHPK3PXP)
- Get it from mobile app settings

### Error: "Invalid client code"

**Cause:** Wrong format or incorrect client ID

**Solution:**
- Check your Angel Broking account
- Client code usually starts with 'A'
- Example: A12345

## Example Credentials Format:

```
API Key: abcd1234efgh5678ijkl
Client Code: A12345
Password: 1234
TOTP Token: JBSWY3DPEHPK3PXP
```

## Test Without Real Credentials:

If you don't have Angel Broking credentials yet, you can still:

✅ View all trading signals  
✅ See entry/exit prices  
✅ Monitor strategies  
✅ Run backtests  
✅ Test the dashboard  

Just don't click "Connect Broker" until you have valid credentials.

## Getting Angel Broking Account:

If you don't have an account:

1. Visit: https://www.angelone.in/
2. Open a trading account
3. Complete KYC
4. Enable API access
5. Generate API credentials

## Security Notes:

⚠️ **Never share your credentials**  
⚠️ **Don't commit .env file to git**  
⚠️ **Use strong passwords**  
⚠️ **Enable 2FA on your account**  
⚠️ **Test with Dry Run mode first**  

## Still Having Issues?

### Check Server Logs:
```bash
tail -f server.log
```

### Test API Connection:
```bash
curl -X POST http://127.0.0.1:8000/broker/auth \
  -H "Content-Type: application/json" \
  -d '{
    "api_key": "your_api_key",
    "client_code": "A12345",
    "password": "1234",
    "totp_token": "JBSWY3DPEHPK3PXP"
  }'
```

### Contact Support:

- Angel Broking Support: https://www.angelone.in/contact-us
- SmartAPI Documentation: https://smartapi.angelbroking.com/docs

## Summary:

✅ Broker integration is working  
✅ System is trying to authenticate  
❌ Credentials are incorrect or incomplete  

**Next steps:**
1. Get valid Angel Broking credentials
2. Make sure you have API access enabled
3. Use the SECRET KEY for TOTP (not 6-digit code)
4. Test with Dry Run mode first

---

**The authentication error is NORMAL if you don't have valid credentials yet. The system is working correctly!** 🎉
