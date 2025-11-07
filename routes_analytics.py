from fastapi import APIRouter, HTTPException
from calculator import compute_standard_deviation

router = APIRouter()

@router.get("/analytics/standard-deviation")
def get_standard_deviation(portfolio_name: str, start_date: str, end_date: str):
    """
    Compute standard deviation of portfolio returns for a given period.
    """
    try:
        value = compute_standard_deviation(portfolio_name, start_date, end_date)
        return {"portfolio": portfolio_name, "metric": "Standard Deviation", "value": value}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

