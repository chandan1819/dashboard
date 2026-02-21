"""
Angel Broking SmartAPI Integration
Handles authentication, order placement, and position management
"""
from __future__ import annotations

from typing import Optional, Dict, List
import pyotp
from logzero import logger
from SmartApi import SmartConnect

from app.core.schemas import Signal


class AngelBrokerConfig:
    """Configuration for Angel Broking API"""
    def __init__(
        self,
        api_key: str,
        client_code: str,
        password: str,
        totp_token: str,
    ):
        self.api_key = api_key
        self.client_code = client_code
        self.password = password
        self.totp_token = totp_token


class AngelBroker:
    """Angel Broking API Integration"""
    
    def __init__(self, config: AngelBrokerConfig):
        self.config = config
        self.smart_api: Optional[SmartConnect] = None
        self.auth_token: Optional[str] = None
        self.refresh_token: Optional[str] = None
        self.feed_token: Optional[str] = None
        self.is_authenticated = False
        
    def authenticate(self) -> bool:
        """
        Authenticate with Angel Broking API
        Returns True if successful, False otherwise
        """
        try:
            # Initialize SmartConnect
            self.smart_api = SmartConnect(api_key=self.config.api_key)
            
            # Handle different TOTP token formats
            totp = None
            totp_token = self.config.totp_token
            
            logger.info(f"Attempting authentication with API Key: {self.config.api_key}")
            logger.info(f"Client Code: {self.config.client_code}")
            logger.info(f"TOTP Token format: {totp_token[:8]}... (length: {len(totp_token)})")
            
            # Try different approaches for TOTP
            if totp_token:
                # Approach 1: Try as base32 TOTP secret
                try:
                    totp = pyotp.TOTP(totp_token).now()
                    logger.info(f"✅ Generated TOTP from base32: {totp}")
                except Exception as e1:
                    logger.warning(f"Failed to generate TOTP as base32: {e1}")
                    
                    # Approach 2: Remove dashes and try again (for UUID format)
                    try:
                        clean_token = totp_token.replace('-', '').replace('_', '').upper()
                        totp = pyotp.TOTP(clean_token).now()
                        logger.info(f"✅ Generated TOTP from cleaned token: {totp}")
                    except Exception as e2:
                        logger.warning(f"Failed to generate TOTP from cleaned token: {e2}")
                        
                        # Approach 3: Use the token directly as TOTP
                        totp = totp_token
                        logger.info(f"Using token directly as TOTP: {totp}")
            else:
                totp = ""
                logger.warning("No TOTP token provided, using empty string")
            
            # Generate session
            logger.info("Calling generateSession...")
            data = self.smart_api.generateSession(
                self.config.client_code,
                self.config.password,
                totp
            )
            
            logger.info(f"Response status: {data.get('status')}")
            logger.info(f"Response message: {data.get('message')}")
            
            if data['status'] == False:
                error_msg = data.get('message', 'Unknown error')
                error_code = data.get('errorcode', 'N/A')
                logger.error(f"Authentication failed: {error_msg} (Code: {error_code})")
                logger.error(f"Full response: {data}")
                return False
            
            # Store tokens
            self.auth_token = data['data']['jwtToken']
            self.refresh_token = data['data']['refreshToken']
            self.feed_token = self.smart_api.getfeedToken()
            self.is_authenticated = True
            
            logger.info("✅ Angel Broking authentication successful")
            return True
            
        except Exception as e:
            logger.error(f"❌ Authentication failed with exception: {e}")
            logger.exception("Full traceback:")
            self.is_authenticated = False
            return False
    
    def get_profile(self) -> Optional[Dict]:
        """Get user profile"""
        if not self.is_authenticated:
            logger.error("Not authenticated. Call authenticate() first.")
            return None
        
        try:
            response = self.smart_api.getProfile(self.refresh_token)
            return response.get('data')
        except Exception as e:
            logger.error(f"Failed to get profile: {e}")
            return None
    
    def place_order(
        self,
        signal: Signal,
        product_type: str = "INTRADAY",
        order_type: str = "LIMIT",
    ) -> Optional[str]:
        """
        Place order based on signal
        
        Args:
            signal: Trading signal
            product_type: INTRADAY, DELIVERY, MARGIN
            order_type: LIMIT, MARKET, STOPLOSS_LIMIT, STOPLOSS_MARKET
            
        Returns:
            Order ID if successful, None otherwise
        """
        if not self.is_authenticated:
            logger.error("Not authenticated. Call authenticate() first.")
            return None
        
        try:
            # Get symbol token (you'll need to implement symbol lookup)
            symbol_token = self._get_symbol_token(signal.symbol)
            if not symbol_token:
                logger.error(f"Symbol token not found for {signal.symbol}")
                return None
            
            # Prepare order parameters
            order_params = {
                "variety": "NORMAL",
                "tradingsymbol": f"{signal.symbol}-EQ",
                "symboltoken": symbol_token,
                "transactiontype": signal.direction,  # BUY or SELL
                "exchange": "NSE",
                "ordertype": order_type,
                "producttype": product_type,
                "duration": "DAY",
                "price": str(signal.entry),
                "squareoff": "0",
                "stoploss": "0",
                "quantity": str(signal.position_size),
            }
            
            # Place order
            order_id = self.smart_api.placeOrder(order_params)
            logger.info(f"✅ Order placed: {signal.symbol} | {signal.direction} | Qty: {signal.position_size} | OrderID: {order_id}")
            
            return order_id
            
        except Exception as e:
            logger.error(f"❌ Order placement failed for {signal.symbol}: {e}")
            return None
    
    def place_bracket_order(
        self,
        signal: Signal,
        product_type: str = "INTRADAY",
    ) -> Optional[str]:
        """
        Place bracket order with stop loss and target
        
        Args:
            signal: Trading signal with entry, stop_loss, and target
            product_type: INTRADAY, DELIVERY, MARGIN
            
        Returns:
            Order ID if successful, None otherwise
        """
        if not self.is_authenticated:
            logger.error("Not authenticated. Call authenticate() first.")
            return None
        
        try:
            symbol_token = self._get_symbol_token(signal.symbol)
            if not symbol_token:
                logger.error(f"Symbol token not found for {signal.symbol}")
                return None
            
            # Calculate stop loss and target points
            if signal.direction == "BUY":
                stoploss_points = signal.entry - signal.stop_loss
                target_points = signal.target - signal.entry
            else:  # SELL
                stoploss_points = signal.stop_loss - signal.entry
                target_points = signal.entry - signal.target
            
            order_params = {
                "variety": "STOPLOSS",
                "tradingsymbol": f"{signal.symbol}-EQ",
                "symboltoken": symbol_token,
                "transactiontype": signal.direction,
                "exchange": "NSE",
                "ordertype": "LIMIT",
                "producttype": product_type,
                "duration": "DAY",
                "price": str(signal.entry),
                "squareoff": str(round(target_points, 2)),
                "stoploss": str(round(stoploss_points, 2)),
                "quantity": str(signal.position_size),
            }
            
            order_id = self.smart_api.placeOrder(order_params)
            logger.info(f"✅ Bracket order placed: {signal.symbol} | SL: {signal.stop_loss} | Target: {signal.target} | OrderID: {order_id}")
            
            return order_id
            
        except Exception as e:
            logger.error(f"❌ Bracket order failed for {signal.symbol}: {e}")
            return None
    
    def modify_order(
        self,
        order_id: str,
        quantity: Optional[int] = None,
        price: Optional[float] = None,
        order_type: Optional[str] = None,
    ) -> bool:
        """Modify existing order"""
        if not self.is_authenticated:
            logger.error("Not authenticated.")
            return False
        
        try:
            modify_params = {
                "variety": "NORMAL",
                "orderid": order_id,
            }
            
            if quantity:
                modify_params["quantity"] = str(quantity)
            if price:
                modify_params["price"] = str(price)
            if order_type:
                modify_params["ordertype"] = order_type
            
            response = self.smart_api.modifyOrder(modify_params)
            logger.info(f"✅ Order modified: {order_id}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Order modification failed: {e}")
            return False
    
    def cancel_order(self, order_id: str, variety: str = "NORMAL") -> bool:
        """Cancel order"""
        if not self.is_authenticated:
            logger.error("Not authenticated.")
            return False
        
        try:
            response = self.smart_api.cancelOrder(order_id, variety)
            logger.info(f"✅ Order cancelled: {order_id}")
            return True
            
        except Exception as e:
            logger.error(f"❌ Order cancellation failed: {e}")
            return False
    
    def get_order_book(self) -> Optional[List[Dict]]:
        """Get all orders"""
        if not self.is_authenticated:
            logger.error("Not authenticated.")
            return None
        
        try:
            response = self.smart_api.orderBook()
            return response.get('data', [])
        except Exception as e:
            logger.error(f"Failed to get order book: {e}")
            return None
    
    def get_positions(self) -> Optional[Dict]:
        """Get current positions"""
        if not self.is_authenticated:
            logger.error("Not authenticated.")
            return None
        
        try:
            response = self.smart_api.position()
            return response.get('data')
        except Exception as e:
            logger.error(f"Failed to get positions: {e}")
            return None
    
    def get_holdings(self) -> Optional[List[Dict]]:
        """Get holdings"""
        if not self.is_authenticated:
            logger.error("Not authenticated.")
            return None
        
        try:
            response = self.smart_api.holding()
            return response.get('data', [])
        except Exception as e:
            logger.error(f"Failed to get holdings: {e}")
            return None
    
    def get_funds(self) -> Optional[Dict]:
        """Get available funds"""
        if not self.is_authenticated:
            logger.error("Not authenticated.")
            return None
        
        try:
            response = self.smart_api.rmsLimit()
            return response.get('data')
        except Exception as e:
            logger.error(f"Failed to get funds: {e}")
            return None
    
    def get_ltp(self, exchange: str, trading_symbol: str, symbol_token: str) -> Optional[float]:
        """Get Last Traded Price"""
        if not self.is_authenticated:
            logger.error("Not authenticated.")
            return None
        
        try:
            ltp_params = {
                "exchange": exchange,
                "tradingsymbol": trading_symbol,
                "symboltoken": symbol_token
            }
            response = self.smart_api.ltpData(ltp_params)
            return float(response['data']['ltp'])
        except Exception as e:
            logger.error(f"Failed to get LTP: {e}")
            return None
    
    def _get_symbol_token(self, symbol: str) -> Optional[str]:
        """
        Get symbol token for NSE symbol
        Uses cached instrument data from Angel Broking
        """
        from app.utils.instrument_cache import get_symbol_token
        
        token = get_symbol_token(symbol)
        if token:
            logger.info(f"Found token for {symbol}: {token}")
        else:
            logger.warning(f"Token not found for {symbol}")
        
        return token
    
    def logout(self) -> bool:
        """Logout and terminate session"""
        if not self.is_authenticated:
            return True
        
        try:
            self.smart_api.terminateSession(self.config.client_code)
            self.is_authenticated = False
            logger.info("✅ Logged out successfully")
            return True
        except Exception as e:
            logger.error(f"Logout failed: {e}")
            return False


class AutoTrader:
    """
    Automated trading engine that executes signals via Angel Broking
    """
    
    def __init__(self, broker: AngelBroker, dry_run: bool = True):
        self.broker = broker
        self.dry_run = dry_run
        self.executed_orders: List[Dict] = []
    
    def execute_signal(
        self,
        signal: Signal,
        product_type: str = "INTRADAY",
        use_bracket_order: bool = True,
    ) -> Optional[str]:
        """
        Execute a trading signal
        
        Args:
            signal: Trading signal to execute
            product_type: INTRADAY, DELIVERY, MARGIN
            use_bracket_order: Use bracket order with SL and target
            
        Returns:
            Order ID if successful
        """
        if self.dry_run:
            logger.info(f"🔵 DRY RUN: Would place order for {signal.symbol}")
            logger.info(f"   {signal.direction} {signal.position_size} @ ₹{signal.entry}")
            logger.info(f"   SL: ₹{signal.stop_loss} | Target: ₹{signal.target}")
            return f"DRY_RUN_{signal.symbol}"
        
        # Real order execution
        if use_bracket_order:
            order_id = self.broker.place_bracket_order(signal, product_type)
        else:
            order_id = self.broker.place_order(signal, product_type)
        
        if order_id:
            self.executed_orders.append({
                "order_id": order_id,
                "signal": signal,
                "timestamp": signal.updated_at,
            })
        
        return order_id
    
    def execute_signals(
        self,
        signals: List[Signal],
        max_orders: int = 10,
        min_confidence: float = 0.70,
        product_type: str = "INTRADAY",
    ) -> List[str]:
        """
        Execute multiple signals with filters
        
        Args:
            signals: List of trading signals
            max_orders: Maximum number of orders to place
            min_confidence: Minimum confidence threshold
            product_type: INTRADAY, DELIVERY, MARGIN
            
        Returns:
            List of order IDs
        """
        order_ids = []
        
        # Filter signals
        filtered_signals = [
            s for s in signals
            if s.confidence >= min_confidence
        ][:max_orders]
        
        logger.info(f"Executing {len(filtered_signals)} signals (filtered from {len(signals)})")
        
        for signal in filtered_signals:
            order_id = self.execute_signal(signal, product_type)
            if order_id:
                order_ids.append(order_id)
        
        logger.info(f"✅ Executed {len(order_ids)} orders successfully")
        return order_ids
    
    def get_execution_summary(self) -> Dict:
        """Get summary of executed orders"""
        return {
            "total_orders": len(self.executed_orders),
            "orders": self.executed_orders,
        }
