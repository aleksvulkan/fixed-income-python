from datetime import date

from fixed_income.conventions import DayCountConvention

class FlatDiscountCurve:
    def __init__(self, valuation_date: date, rate: float, day_count: DayCountConvention):
        self.valuation_date = valuation_date
        self.rate = rate
        self.day_count = day_count

    def year_fraction(self, target_date: date) -> float:
        return self.day_count.year_fraction(
            self.valuation_date,
            target_date
        )
    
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