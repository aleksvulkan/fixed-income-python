from datetime import date

import matplotlib.pyplot as plt

from fixed_income.instruments import FixedRateBond
from fixed_income.curves import FlatDiscountCurve
from fixed_income.pricing import BondPricer

import numpy as np


"""
Using FixedRateBond with:
face value = 100
coupon = 0.05
settlement date = 2026-05-08
maturity date (5 years) = 2031-5-8
coupon frequency = 2 times a year



"""

rates = np.linspace(0.01, 0.08, 50)
face_value = 100
coupon = 0.05
settlement_date = date(2026, 5, 8)
maturity_date = date(2031, 5, 8)
coupon_frequency = 2


bond = FixedRateBond(
    face_value=face_value,
    coupon_rate = coupon,
    issue_date = settlement_date,
    maturity_date = maturity_date,
    coupon_frequency = coupon_frequency
)
prices = []

for rate in rates:
    curve = FlatDiscountCurve(
        valuation_date = settlement_date,
        rate = rate
    )

    pricer = BondPricer(
        bond = bond,
        curve = curve
    )
    price = pricer.dirty_price(settlement_date = settlement_date)
    prices.append(price)

plt.plot(rates * 100, prices)
plt.xlabel("Interest Rate")
plt.ylabel("Bond Dirty Price")
plt.title("5-Year Fixed Rate Bond Price vs Interest Rate")
plt.grid(True)
plt.show()
