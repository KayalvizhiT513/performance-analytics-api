import os
import requests
from dotenv import load_dotenv

load_dotenv()

DATA_API_URL = os.getenv("DATA_API_URL", "http://localhost:8000")
FORMULA_API_URL = os.getenv("FORMULA_API_URL", "http://localhost:8001")

def compute_standard_deviation(portfolio_name: str, start_date: str, end_date: str):
    # Get portfolios
    response = requests.get(f"{DATA_API_URL}/portfolios")
    response.raise_for_status()
    portfolios = response.json()
    portfolio = next((p for p in portfolios if p["portfolio_name"] == portfolio_name), None)
    if not portfolio:
        raise ValueError("Portfolio not found")

    # Fetch returns for that portfolio
    params = {
        "portfolio_id": portfolio["id"],
        "start_date": start_date,
        "end_date": end_date
    }
    response = requests.get(f"{DATA_API_URL}/portfolio-returns", params=params)
    response.raise_for_status()
    returns_data = response.json()

    # Extract returns list
    returns = [r["portfolio_return"] for r in returns_data]

    # Compute standard deviation
    payload = {
        "metric": "standard_deviation",
        "inputs": {"returns": returns}
    }
    response = requests.post(f"{FORMULA_API_URL}/compute", json=payload)
    response.raise_for_status()
    result = response.json()
    return float(result["value"])
