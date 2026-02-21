from pathlib import Path
from typing import Optional
import os

from fastapi import APIRouter, Request, BackgroundTasks, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.core.config import settings
from app.core.schemas import HealthResponse, ScanRequest, ScanResponse
from app.services.formatter import format_daily_shortlist
from app.services.signal_engine import generate_signals
from app.services.backtester import Backtester
from app.data.symbols import DEFAULT_NSE_SYMBOLS

# Try to import broker integration (optional)
try:
    from dotenv import load_dotenv
    from app.brokers.angel_broker import AngelBroker, AngelBrokerConfig, AutoTrader
    load_dotenv()
    BROKER_AVAILABLE = True
except ImportError as e:
    BROKER_AVAILABLE = False
    AngelBroker = None
    AngelBrokerConfig = None
    AutoTrader = None
    print(f"⚠️  Broker integration disabled: {e}")
    print("   To enable: pip install smartapi-python pyotp logzero python-dotenv")

router = APIRouter()
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parent.parent / "templates"))


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")


@router.post("/scan", response_model=ScanResponse)
def scan_market(payload: ScanRequest) -> ScanResponse:
    signals = generate_signals(payload)
    message = format_daily_shortlist(signals, top_n=payload.top_n)
    return ScanResponse(count=len(signals), signals=signals, best_to_trade=message)


@router.get("/signals", response_model=ScanResponse)
def get_signals() -> ScanResponse:
    payload = ScanRequest(
        capital=settings.default_capital,
        risk_per_trade_pct=settings.default_risk_per_trade_pct,
        min_rr=settings.default_min_rr,
        top_n=settings.default_top_n,
        data_mode=settings.default_data_mode,
        interval=settings.default_interval,
    )
    signals = generate_signals(payload)
    message = format_daily_shortlist(signals, top_n=payload.top_n)
    return ScanResponse(count=len(signals), signals=signals, best_to_trade=message)


@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("dashboard.html", {"request": request})


@router.get("/broker/status")
def broker_status() -> JSONResponse:
    """Check if broker integration is available"""
    return JSONResponse({
        "available": BROKER_AVAILABLE,
        "message": "Broker integration ready" if BROKER_AVAILABLE else "Install packages: pip install smartapi-python pyotp logzero python-dotenv"
    })


class BacktestRequest(BaseModel):
    symbols: Optional[list[str]] = None
    days: int = 90
    interval: str = "1d"
    capital: float = 100000
    risk_per_trade_pct: float = 1.0
    min_rr: float = 1.5


@router.post("/backtest")
def run_backtest(payload: BacktestRequest) -> JSONResponse:
    """Run backtest on specified symbols"""
    symbols = payload.symbols or DEFAULT_NSE_SYMBOLS[:10]  # Default to first 10 for speed
    
    backtester = Backtester(
        capital=payload.capital,
        risk_per_trade_pct=payload.risk_per_trade_pct,
        min_rr=payload.min_rr,
    )
    
    result = backtester.backtest_portfolio(symbols, payload.days, payload.interval)
    report = backtester.generate_report(result)
    
    # Return structured data
    return JSONResponse({
        "report": report,
        "metrics": {
            "total_trades": result.total_trades,
            "winning_trades": result.winning_trades,
            "losing_trades": result.losing_trades,
            "win_rate": round(result.win_rate, 2),
            "total_pnl": round(result.total_pnl, 2),
            "total_pnl_pct": round(result.total_pnl_pct, 2),
            "avg_win": round(result.avg_win, 2),
            "avg_loss": round(result.avg_loss, 2),
            "avg_rr_realized": round(result.avg_rr_realized, 2),
            "profit_factor": round(result.profit_factor, 2),
            "expectancy": round(result.expectancy, 2),
            "max_drawdown": round(result.max_drawdown, 2),
            "max_consecutive_losses": result.max_consecutive_losses,
        },
        "strategy_performance": result.strategy_performance,
        "sample_trades": [
            {
                "symbol": t.symbol,
                "strategy": t.strategy,
                "entry": t.entry,
                "exit": t.exit_price,
                "pnl": round(t.pnl, 2),
                "status": t.status,
                "exit_reason": t.exit_reason,
            }
            for t in result.trades[:20]  # First 20 trades as sample
        ]
    })


# ============================================================================
# BROKER INTEGRATION ENDPOINTS
# ============================================================================

class BrokerAuthRequest(BaseModel):
    api_key: str
    client_code: str
    password: str
    totp_token: str


class ExecuteSignalsRequest(BaseModel):
    max_orders: int = 10
    min_confidence: float = 0.75
    product_type: str = "INTRADAY"
    dry_run: bool = True


# Global broker instance (in production, use proper session management)
_broker_instance: Optional[AngelBroker] = None


@router.post("/broker/auth")
def authenticate_broker(payload: BrokerAuthRequest) -> JSONResponse:
    """Authenticate with Angel Broking"""
    global _broker_instance
    
    if not BROKER_AVAILABLE:
        return JSONResponse({
            "status": "error",
            "message": "Broker integration not available. Install dependencies: pip install smartapi-python pyotp logzero python-dotenv",
        }, status_code=503)
    
    try:
        config = AngelBrokerConfig(
            api_key=payload.api_key,
            client_code=payload.client_code,
            password=payload.password,
            totp_token=payload.totp_token,
        )
        
        broker = AngelBroker(config)
        success = broker.authenticate()
        
        if success:
            _broker_instance = broker
            profile = broker.get_profile()
            
            return JSONResponse({
                "status": "success",
                "message": "Authentication successful",
                "profile": profile,
            })
        else:
            return JSONResponse({
                "status": "error",
                "message": "Authentication failed",
            }, status_code=401)
            
    except Exception as e:
        return JSONResponse({
            "status": "error",
            "message": str(e),
        }, status_code=500)


@router.get("/broker/profile")
def get_broker_profile() -> JSONResponse:
    """Get broker profile"""
    if not _broker_instance or not _broker_instance.is_authenticated:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    profile = _broker_instance.get_profile()
    return JSONResponse({"profile": profile})


@router.get("/broker/positions")
def get_positions() -> JSONResponse:
    """Get current positions"""
    if not _broker_instance or not _broker_instance.is_authenticated:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    positions = _broker_instance.get_positions()
    return JSONResponse({"positions": positions})


@router.get("/broker/orders")
def get_orders() -> JSONResponse:
    """Get order book"""
    if not _broker_instance or not _broker_instance.is_authenticated:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    orders = _broker_instance.get_order_book()
    return JSONResponse({"orders": orders})


@router.get("/broker/funds")
def get_funds() -> JSONResponse:
    """Get available funds"""
    if not _broker_instance or not _broker_instance.is_authenticated:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    funds = _broker_instance.get_funds()
    return JSONResponse({"funds": funds})


@router.post("/broker/execute")
def execute_signals(payload: ExecuteSignalsRequest) -> JSONResponse:
    """Execute trading signals via broker"""
    if not _broker_instance or not _broker_instance.is_authenticated:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        # Generate signals
        scan_request = ScanRequest(
            capital=settings.default_capital,
            risk_per_trade_pct=settings.default_risk_per_trade_pct,
            min_rr=settings.default_min_rr,
            top_n=payload.max_orders,
            data_mode=settings.default_data_mode,
            interval=settings.default_interval,
        )
        signals = generate_signals(scan_request)
        
        # Execute via broker
        trader = AutoTrader(_broker_instance, dry_run=payload.dry_run)
        order_ids = trader.execute_signals(
            signals,
            max_orders=payload.max_orders,
            min_confidence=payload.min_confidence,
            product_type=payload.product_type,
        )
        
        summary = trader.get_execution_summary()
        
        return JSONResponse({
            "status": "success",
            "dry_run": payload.dry_run,
            "signals_generated": len(signals),
            "orders_placed": len(order_ids),
            "order_ids": order_ids,
            "summary": summary,
        })
        
    except Exception as e:
        return JSONResponse({
            "status": "error",
            "message": str(e),
        }, status_code=500)


@router.post("/broker/place-order")
def place_single_order(payload: dict) -> JSONResponse:
    """Place a single order for a specific signal"""
    if not _broker_instance or not _broker_instance.is_authenticated:
        raise HTTPException(status_code=401, detail="Not authenticated")
    
    try:
        from app.core.schemas import Signal
        
        # Create signal object from payload
        signal = Signal(
            symbol=payload['symbol'],
            strategy=payload.get('strategy', 'manual'),
            direction=payload['direction'],
            entry=float(payload['entry']),
            stop_loss=float(payload['stop_loss']),
            target=float(payload['target']),
            rr=float(payload.get('rr', 2.0)),
            confidence=float(payload.get('confidence', 0.75)),
            position_size=int(payload.get('quantity', 1)),
            risk_amount=float(payload.get('risk_amount', 1000)),
            note=payload.get('note', '')
        )
        
        # Place order
        product_type = payload.get('product_type', 'INTRADAY')
        order_type = payload.get('order_type', 'LIMIT')
        dry_run = payload.get('dry_run', False)
        
        if dry_run:
            # Simulate order placement
            order_id = f"DRY_RUN_{signal.symbol}_{signal.direction}"
            return JSONResponse({
                "status": "success",
                "dry_run": True,
                "order_id": order_id,
                "message": f"DRY RUN: Would place {signal.direction} order for {signal.symbol}",
                "details": {
                    "symbol": signal.symbol,
                    "direction": signal.direction,
                    "quantity": signal.position_size,
                    "entry": signal.entry,
                    "stop_loss": signal.stop_loss,
                    "target": signal.target,
                    "product_type": product_type,
                    "order_type": order_type
                }
            })
        else:
            # Place real order
            order_id = _broker_instance.place_order(
                signal=signal,
                product_type=product_type,
                order_type=order_type
            )
            
            return JSONResponse({
                "status": "success",
                "dry_run": False,
                "order_id": order_id,
                "message": f"Order placed successfully for {signal.symbol}",
                "details": {
                    "symbol": signal.symbol,
                    "direction": signal.direction,
                    "quantity": signal.position_size,
                    "entry": signal.entry,
                    "stop_loss": signal.stop_loss,
                    "target": signal.target,
                    "product_type": product_type,
                    "order_type": order_type
                }
            })
        
    except Exception as e:
        return JSONResponse({
            "status": "error",
            "message": str(e),
        }, status_code=500)


@router.post("/broker/logout")
def logout_broker() -> JSONResponse:
    """Logout from broker"""
    global _broker_instance
    
    if _broker_instance:
        _broker_instance.logout()
        _broker_instance = None
    
    return JSONResponse({"status": "success", "message": "Logged out"})


@router.get("/symbols/nifty50")
def get_nifty50_symbols() -> JSONResponse:
    """Get Nifty 50 symbols from Angel Broking API"""
    try:
        from app.utils.instrument_cache import get_nifty_50_symbols
        symbols = get_nifty_50_symbols()
        
        return JSONResponse({
            "status": "success",
            "count": len(symbols),
            "symbols": symbols,
            "source": "Angel Broking API"
        })
    except Exception as e:
        return JSONResponse({
            "status": "error",
            "message": str(e)
        }, status_code=500)


@router.get("/symbols/all")
def get_all_symbols() -> JSONResponse:
    """Get all NSE symbols from Angel Broking API"""
    try:
        from app.utils.instrument_cache import get_all_nse_symbols
        symbols = get_all_nse_symbols()
        
        return JSONResponse({
            "status": "success",
            "count": len(symbols),
            "symbols": symbols[:100],  # Return first 100 for performance
            "total": len(symbols),
            "source": "Angel Broking API"
        })
    except Exception as e:
        return JSONResponse({
            "status": "error",
            "message": str(e)
        }, status_code=500)


@router.get("/symbols/liquid")
def get_liquid_symbols() -> JSONResponse:
    """Get top liquid NSE symbols from Angel Broking API"""
    try:
        from app.utils.instrument_cache import get_top_liquid_symbols
        limit = 100
        symbols = get_top_liquid_symbols(limit)
        
        return JSONResponse({
            "status": "success",
            "count": len(symbols),
            "symbols": symbols,
            "source": "Angel Broking API"
        })
    except Exception as e:
        return JSONResponse({
            "status": "error",
            "message": str(e)
        }, status_code=500)


@router.get("/symbols/search/{query}")
def search_symbols(query: str) -> JSONResponse:
    """Search symbols in Angel Broking API"""
    try:
        from app.utils.instrument_cache import _cache
        results = _cache.search(query, limit=20)
        
        return JSONResponse({
            "status": "success",
            "count": len(results),
            "results": results,
            "source": "Angel Broking API"
        })
    except Exception as e:
        return JSONResponse({
            "status": "error",
            "message": str(e)
        }, status_code=500)

