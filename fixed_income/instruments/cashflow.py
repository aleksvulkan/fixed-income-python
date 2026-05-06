import pandas as pd
import numpy as np
from datetime import date

class CashFlow:
    """
    Value = sum of discounted future cashflows

    A cashflow represents a payment on a specified date.

    For a fixed rate bond, the cashflows are usually:
        - Coupon
        - Coupon
        - ...
        - Final coupon + principle amount

    Example:
    A 5 year bond has:
    Face value: 100
    Coupon rate: 5%
    Coupon frequency: semi annual

    So bond pays 2.5 every 0.5 years.

    Each payment is a cashflow:
        - CashFlow(date(2026, 7, 1), 2.5)


    Dirty price = sum(cashflow amount * discount factor)

    So if you have:
    Cashflow 1: 2.5 in 6 months
    Cashflow 2: 102.5 in 1 year

    And discount factors:
    6-month DF: .98
    1-year DF: .98

    price = 2.5 * 0.98 + 102.5 * 0.98

    Cashflow should have following params(payment_date, amount, cashflow_type)

    payment_date = 2027-01-01
    amount = 2.5
    cashflow_type = "coupon"

    payment_date = 2027-01-01
    amount = 102.5
    cashflow_type = "coupon_and_principle"
    """
    def __init__(self, payment_date: date, amount: float, cashflow_type: str = "coupon"):
        self.payment_date = payment_date
        self.amount = amount
        self.cashflow_type = cashflow_type

    def __repr__(self) -> str:
        return (
            f"CashFlow("
            f"payment_date = {self.payment_date!r}, "
            f"amount = {self.amount!r}, "
            f"cashflow_type = {self.cashflow_type!r}" 
            f")"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, CashFlow):
            return False
        return (
            self.payment_date == other.payment_date
            and self.amount == other.amount  
            and self.cashflow_type == other.cashflow_type
        )
    def is_after(self, settlement_date: date) -> bool:
        return self.payment_date > settlement_date
    
    def is_on_or_after(self, settlement_date: date) -> bool:
        return self.payment_date >= settlement_date
