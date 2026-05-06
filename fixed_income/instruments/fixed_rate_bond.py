from datetime import date
from fixed_income.instruments.cashflow import CashFlow

"""
face value
coupon rate
issue date
maturity date
coupon frequency

Methods should be:
What is the coupon amount?
What dates does it pay its coupons?
what cashflows does it generate?

"""
def add_months(original_date: date, months: int) -> date:
        month = original_date.month - 1 + months
        year = original_date.year + month // 12
        month = month % 12 + 1
        day = original_date.day

        return date(year, month, day)


class FixedRateBond:
    def __init__(
            self, 
            face_value: float, 
            coupon_rate: float, 
            issue_date: date, 
            maturity_date: date, 
            coupon_frequency: int
            ):
        
        self.face_value = face_value
        self.coupon_rate = coupon_rate
        self.issue_date = issue_date
        self.maturity_date = maturity_date
        self.coupon_frequency = coupon_frequency

    def coupon_amount(self) -> float:
        return self.face_value * self.coupon_rate / self.coupon_frequency
    
    
    def coupon_dates(self) -> list[date]:
        months_between_coupons = 12 // self.coupon_frequency

        coupon_dates = []
        current_date = add_months(self.issue_date, months_between_coupons)

        while current_date <= self.maturity_date:
            coupon_dates.append(current_date)
            current_date = add_months(current_date, months_between_coupons)

        return coupon_dates
    
    def cashflows(self) -> list[CashFlow]:
        cashflows = [] 

        for coupon_date in self.coupon_dates():
            amount = self.coupon_amount()
            cashflow_type = "coupon"

            if coupon_date == self.maturity_date:
                amount += self.face_value
                cashflow_type = "coupon_and_principal"
            
            cashflows.append(
                CashFlow(
                    payment_date = coupon_date,
                    amount = amount,
                    cashflow_type = cashflow_type
                )
            )
            

        return cashflows


if __name__ == "__main__":
    bond = FixedRateBond(
        face_value=100,
        coupon_rate=0.05,
        issue_date=date(2024, 1, 1),
        maturity_date=date(2026, 1, 1),
        coupon_frequency=2
    ) 

    print(bond.coupon_amount())
    print(bond.coupon_dates())
    print(bond.cashflows())