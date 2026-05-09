# Debt Tracker

![Python](https://img.shields.io/badge/Python-3.11-3776ab?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688?logo=fastapi&logoColor=white)

## Overview
Debt-payoff planner with snowball and avalanche strategies, log monthly payments, interest breakdown chart, and payoff-date forecast.

## Features
- Manage debts (create, read, update, delete)
- Calculate payoff projections
- Support for snowball and avalanche methods

## Tech Stack
- Python 3.11
- FastAPI
- Pydantic

## Getting Started
### Prerequisites
- Python 3.11+
- pip

### Installation
```bash
pip install -r requirements.txt
```

### Run
```bash
uvicorn app.main:app --reload
```

## Project Structure
```text
.
├── app/
│   ├── main.py
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   └── store.py
└── requirements.txt
```

## Available Scripts
- `uvicorn app.main:app --reload` - Start development server

## License
MIT

## Author
Built by [@Edx0n](https://github.com/Edx0n)