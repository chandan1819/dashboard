#!/bin/bash
# Start server using virtual environment's Python

.venv/bin/python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
