#!/usr/bin/env python3
"""
Live trading script with Angel Broking integration
"""
import argparse
import sys
import os
from dotenv import load_dotenv

from app.brokers.angel_broker import AngelBroker, AngelBrokerConfig, AutoTrader
from app.services.signal_engine import generate_signals
from app.core.schemas import ScanRequest
from app.core.config import settings

# Load environment variables
load_dotenv()


def main():
    parser = argparse.ArgumentParser(description="Live Trading with Angel Broking")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        default=True,
        help="Dry run mode (no real orders)",
    )
    parser.add_argument(
        "--max-orders",
        type=int,
        default=5,
        help="Maximum number of orders to place (default: 5)",
    )
    parser.add_argument(
        "--min-confidence",
        type=float,
        default=0.75,
        help="Minimum confidence threshold (default: 0.75)",
    )
    parser.add_argument(
        "--product-type",
        type=str,
        default="INTRADAY",
        choices=["INTRADAY", "DELIVERY", "MARGIN"],
        help="Product type (default: INTRADAY)",
    )
    parser.add_argument(
        "--use-bracket",
        action="store_true",
        help="Use bracket orders with SL and target",
    )
    
    args = parser.parse_args()
    
    # Get credentials from environment
    api_key = os.getenv("ANGEL_API_KEY")
    client_code = os.getenv("ANGEL_CLIENT_CODE")
    password = os.getenv("ANGEL_PASSWORD")
    totp_token = os.getenv("ANGEL_TOTP_TOKEN")
    
    if not all([api_key, client_code, password, totp_token]):
        print("❌ Error: Missing Angel Broking credentials in .env file")
        print("\nPlease create a .env file with:")
        print("  ANGEL_API_KEY=your_api_key")
        print("  ANGEL_CLIENT_CODE=your_client_code")
        print("  ANGEL_PASSWORD=your_password")
        print("  ANGEL_TOTP_TOKEN=your_totp_token")
        print("\nSee .env.example for reference")
        return 1
    
    print("=" * 80)
    print("NSE TRADING ASSISTANT - LIVE TRADING")
    print("=" * 80)
    print()
    
    if args.dry_run:
        print("🔵 MODE: DRY RUN (No real orders will be placed)")
    else:
        print("🔴 MODE: LIVE TRADING (Real orders will be placed!)")
        confirm = input("\n⚠️  Are you sure you want to trade live? (yes/no): ")
        if confirm.lower() != "yes":
            print("Cancelled.")
            return 0
    
    print()
    print(f"Settings:")
    print(f"  Max Orders: {args.max_orders}")
    print(f"  Min Confidence: {args.min_confidence}")
    print(f"  Product Type: {args.product_type}")
    print(f"  Bracket Orders: {args.use_bracket}")
    print()
    print("-" * 80)
    print()
    
    # Initialize broker
    print("🔐 Authenticating with Angel Broking...")
    config = AngelBrokerConfig(
        api_key=api_key,
        client_code=client_code,
        password=password,
        totp_token=totp_token,
    )
    
    broker = AngelBroker(config)
    if not broker.authenticate():
        print("❌ Authentication failed!")
        return 1
    
    print("✅ Authentication successful!")
    print()
    
    # Get profile
    profile = broker.get_profile()
    if profile:
        print(f"👤 Account: {profile.get('name', 'N/A')}")
        print(f"📧 Email: {profile.get('email', 'N/A')}")
        print()
    
    # Get funds
    funds = broker.get_funds()
    if funds:
        print(f"💰 Available Funds: ₹{funds.get('availablecash', 0):,.2f}")
        print()
    
    print("-" * 80)
    print()
    
    # Generate signals
    print("📊 Generating trading signals...")
    scan_request = ScanRequest(
        capital=settings.default_capital,
        risk_per_trade_pct=settings.default_risk_per_trade_pct,
        min_rr=settings.default_min_rr,
        top_n=args.max_orders * 2,  # Generate more, filter later
        data_mode="live",
        interval=settings.default_interval,
    )
    
    signals = generate_signals(scan_request)
    print(f"✅ Generated {len(signals)} signals")
    print()
    
    # Filter signals
    filtered_signals = [
        s for s in signals
        if s.confidence >= args.min_confidence
    ][:args.max_orders]
    
    print(f"📋 Filtered to {len(filtered_signals)} high-confidence signals:")
    print()
    for i, signal in enumerate(filtered_signals, 1):
        print(f"{i}. {signal.symbol} | {signal.strategy} | {signal.direction}")
        print(f"   Entry: ₹{signal.entry} | SL: ₹{signal.stop_loss} | Target: ₹{signal.target}")
        print(f"   RR: {signal.rr}x | Confidence: {signal.confidence} | Qty: {signal.position_size}")
        print()
    
    if not filtered_signals:
        print("⚠️  No signals meet the criteria. Exiting.")
        broker.logout()
        return 0
    
    print("-" * 80)
    print()
    
    # Execute signals
    trader = AutoTrader(broker, dry_run=args.dry_run)
    
    print(f"🚀 Executing {len(filtered_signals)} signals...")
    print()
    
    order_ids = []
    for signal in filtered_signals:
        if args.use_bracket:
            order_id = trader.execute_signal(signal, args.product_type, use_bracket_order=True)
        else:
            order_id = trader.execute_signal(signal, args.product_type, use_bracket_order=False)
        
        if order_id:
            order_ids.append(order_id)
    
    print()
    print("-" * 80)
    print()
    print(f"✅ Execution complete!")
    print(f"   Orders placed: {len(order_ids)}")
    print()
    
    if not args.dry_run and order_ids:
        print("📋 Order IDs:")
        for i, order_id in enumerate(order_ids, 1):
            print(f"   {i}. {order_id}")
        print()
        
        # Get order book
        print("📖 Fetching order book...")
        orders = broker.get_order_book()
        if orders:
            print(f"   Total orders in book: {len(orders)}")
    
    # Logout
    print()
    print("👋 Logging out...")
    broker.logout()
    print("✅ Done!")
    print()
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
