# Distributed Paper Trading Platform

A full-stack paper trading simulation platform built to demonstrate backend engineering, distributed systems, caching architecture, asynchronous task processing, frontend integration, and security engineering.

## Overview

This project simulates a stock trading platform where users can:

* Register and authenticate with JWT
* Buy and sell stocks using live market prices
* Track holdings and portfolio performance
* View transaction history
* Monitor live portfolio analytics
* Experience real-time market price updates
* Interact with a frontend trading dashboard

The project also includes intentionally vulnerable security labs that reproduce real-world backend vulnerabilities and demonstrates proper mitigation strategies.

---

## Tech Stack

### Backend

* Python
* Django
* Django REST Framework
* PostgreSQL
* Redis
* Celery
* Celery Beat
* Docker
* yfinance API

### Frontend

* Next.js
* React
* TypeScript
* Axios
* Recharts
* Tailwind CSS

---

## Core Features

### Authentication

* JWT authentication using access + refresh tokens
* Protected API routes
* Frontend login integration
* Axios auth interceptor

### Trading Engine

* Buy stock endpoint
* Sell stock endpoint
* Portfolio holdings management
* Weighted average buy price calculation
* Immutable transaction ledger

### Portfolio Analytics

* Cash balance tracking
* Portfolio market valuation
* Unrealized PnL calculation
* Total account value calculation

### Market Data Layer

* Live stock price retrieval using yfinance
* Redis cache-aside pattern
* Cached stock prices with TTL expiration

### Background Workers

* Celery worker integration
* Periodic stock price refresh
* Celery Beat scheduler
* Redis broker

### Frontend Dashboard

* Login page
* Dashboard
* Holdings table
* Buy stock form
* Sell stock form
* Portfolio allocation pie chart
* Auto-refresh
* Logout
* Loading states
* Error handling

---

## Security Engineering Labs

### Security Lab 1 — Race Condition Attack

Intentional vulnerability:

* Multiple concurrent buy requests
* Double spending issue

Mitigation:

* Database row locking
* select_for_update()
* transaction.atomic()

---

### Security Lab 2 — Parameter Tampering Attack

Intentional vulnerability:

Backend trusted attacker-supplied price.

Example attack:

Buy AAPL stock for $0.01

Mitigation:

* Ignore client financial parameters
* Fetch trusted server-side market price

---

## Architecture

Frontend (Next.js)

↓

Axios + JWT interceptor

↓

Django REST Framework

↓

Trading Engine

↓

PostgreSQL

↓

Redis cache layer

↓

Celery background workers

↓

Celery Beat scheduler

↓

Live market data via yfinance

---

## Project Structure

paper-trading-platform/

backend/

frontend/

docker-compose.yml

security_tests/

docs/

---

## Future Improvements

* Deployment
* WebSocket live price streaming
* Candlestick charts
* Historical PnL graph
* Order book simulation
* Limit orders
* Multi-user leaderboard

---

## Learning Objectives

This project was built to learn:

* Backend engineering
* Distributed systems
* Docker containerization
* Asynchronous processing
* Redis caching architecture
* REST API design
* Frontend/backend integration
* Security vulnerability reproduction
* Security patching

---

## Author

Built as a backend engineering and security engineering portfolio project.
