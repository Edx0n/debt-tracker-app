from typing import List, Dict
from .schemas import Debt

data: Dict[int, Debt] = {
    1: Debt(id=1, name="Credit Card", balance=5000.0, interest_rate=19.9, min_payment=150.0),
    2: Debt(id=2, name="Student Loan", balance=15000.0, interest_rate=4.5, min_payment=200.0),
    3: Debt(id=3, name="Car Loan", balance=8000.0, interest_rate=6.2, min_payment=250.0)
}