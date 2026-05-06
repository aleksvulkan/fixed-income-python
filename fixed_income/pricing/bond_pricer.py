from datetime import date

class BondPricer:
    def __init__(self, bond, curve):
        self.bond = bond
        self.curve = curve

    def dirty_price(self, settlement_date: date) -> float:
        price = 0.0

        for cashflow in self.bond.cashflows():
            if cashflow.payment_date > settlement_date:
                discount_factor = self.curve.discount_factor(cashflow.payment_date)
                price += cashflow.amount * discount_factor
        return price
    