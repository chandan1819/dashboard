from pathlib import Path

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from app.core.config import settings
from app.core.schemas import HealthResponse, ScanRequest, ScanResponse
from app.services.formatter import format_daily_shortlist
from app.services.signal_engine import generate_signals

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
