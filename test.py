from datetime import date
from fixed_income.instruments.fixed_rate_bond import FixedRateBond
from fixed_income.curves.flat_discount_curve import FlatDiscountCurve
from fixed_income.pricing.bond_pricer import BondPricer
from fixed_income.instruments.cashflow import CashFlow
from fixed_income.conventions.day_count import Actual360, Actual365


cf1 = CashFlow(date(2027, 1, 1), 2.5)
cf2 = CashFlow(date(2027, 1, 1), 2.5)

print(cf1)
print(cf1 == cf2)
print(cf1.is_after(date(2026, 1, 1)))


bond = FixedRateBond(
    face_value = 100,
    coupon_rate = 0.05,
    issue_date = date(2024, 1, 1),
    maturity_date = date(2029, 1, 1),
    coupon_frequency = 2
)

print(bond.coupon_amount())
print(bond.coupon_dates())
print(bond.cashflows())


curve = FlatDiscountCurve(
    valuation_date = date(2024, 1, 1),
    rate = 0.04,
    day_count = Actual365()
)

print(curve.year_fraction(date(2025, 1, 1)))
print(curve.discount_factor(date(2025, 1, 1)))


pricer = BondPricer(
    bond = bond,
    curve = curve
)

print(pricer.dirty_price(settlement_date = date(2024, 1, 1)))

print(f"Testing my new branch")

""" Lets try pricing a simple 5 year bond using our model"""
trade_date = date(2026, 5, 6)
settlement_date = date(2026, 5, 8)


curve2 = FlatDiscountCurve(
    valuation_date = trade_date,
    rate = 0.08,
    day_count=Actual365()
)

bond1 = FixedRateBond(
    face_value=100,
    coupon_rate=0.05,
    issue_date=settlement_date,
    maturity_date=date(2031, 5, 8),
    coupon_frequency=2
)
pricer2 = BondPricer(
    bond = bond1,
    curve = curve2
)

print(pricer2.dirty_price(settlement_date=settlement_date))