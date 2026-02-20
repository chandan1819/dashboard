# NSE Trading Assistant (MVP - Paper Trading)

A local-first MVP scaffold for an **NSE trading assistant** focused on:
- Market scanning on mock OHLC data
- Signal generation from placeholder strategies
- Basic risk filtering and position sizing
- A daily shortlist formatter for "best to trade" ideas

> **Important:** This project is for paper-trading / educational prototyping only.
> It does **not** execute orders and has **no live broker integration**.

---

## Architecture

```text
nse_trading_assistant/
├── app/
│   ├── main.py                  # FastAPI app + endpoints
│   ├── api/
│   │   └── routes.py            # /health, /scan, /signals, /dashboard
│   ├── templates/
│   │   └── dashboard.html       # lightweight live UI (auto-refresh)
│   ├── core/
│   │   ├── config.py            # app settings/constants
│   │   ├── schemas.py           # Pydantic signal/request/response models
│   │   └── risk_manager.py      # position sizing + RR filter
│   ├── services/
│   │   ├── mock_data.py         # mock OHLC generator
│   │   ├── strategies.py        # trend breakout, pullback, mean reversion
│   │   ├── signal_engine.py     # orchestrates strategies + risk manager
│   │   └── formatter.py         # daily "best to trade" message formatter
│   └── data/
│       └── symbols.py           # default NSE symbol list (mock)
├── requirements.txt
└── README.md
```

### Request flow
1. Endpoint receives scan parameters (or uses defaults).
2. Mock OHLC is generated for each symbol.
3. Strategy engine runs 3 placeholder strategies.
4. Risk manager applies RR filter and computes position sizing.
5. Signals are ranked and returned.
6. Daily formatter builds human-readable shortlist.

---

## Endpoints

### `GET /health`
Basic health check.

### `POST /scan`
Runs full scan and returns:
- generated signals
- shortlist message (`best_to_trade`)

### `GET /signals`
Alias style endpoint to quickly fetch latest generated signals from a fresh run (default settings).

### `GET /dashboard`
Live dashboard page for signals. It pulls data from `/signals` in the browser and auto-refreshes every 25 seconds.

Dashboard includes:
- Summary cards: total signals, buy count, sell count, top 3 suggestions
- Live signal table with: symbol, strategy, direction badge (BUY/SELL), entry, SL, target, RR, confidence, note, updated time

---

## Setup

### 1) Create virtual environment

```bash
cd nse_trading_assistant
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

### 3) Run API

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4) Open docs

- Swagger UI: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/health`
- Dashboard: `http://127.0.0.1:8000/dashboard`

---

## Example API usage

### Health
```bash
curl http://127.0.0.1:8000/health
```

### Scan
```bash
curl -X POST http://127.0.0.1:8000/scan \
  -H "Content-Type: application/json" \
  -d '{"capital": 200000, "risk_per_trade_pct": 1.0, "top_n": 5}'
```

### Signals
```bash
curl http://127.0.0.1:8000/signals
```

### Dashboard
Open in browser:
```text
http://127.0.0.1:8000/dashboard
```
The page auto-refreshes live signals every ~25 seconds.

---

## Notes / Next Steps

- Replace mock data with historical/live data adapters.
- Add backtesting and metrics (win rate, max drawdown, expectancy).
- Add strategy parameterization and per-symbol volatility adjustments.
- Add persistence (SQLite/Postgres) for scan history.
- Add auth and user-level watchlists.

Again: **No order execution is implemented in this MVP.**
