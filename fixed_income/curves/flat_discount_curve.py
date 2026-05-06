from datetime import date

class FlatDiscountCurve:
    def __init__(self, valuation_date: date, rate: float):
        self.valuation_date = valuation_date
        self.rate = rate

    def year_fraction(self, target_date: date) -> float:
        return (target_date - self.valuation_date).days / 365
    
    def discount_factor(self, target_date: date) -> float:
        t = self.year_fraction(target_date)
        return 1 / ((1 + self.rate) ** t)
    
if __name__ == "__main__":
    curve = FlatDiscountCurve(
        valuation_date = date(2024, 1, 1),
        rate = 0.04
    )
    df = curve.discount_factor(date(2025, 1, 1))
    print(df)