"""Backlog idea #240374 (housing_lead_regime). Generated from research/backlog.jsonl.

Watch homebuilder stocks (ITB or XHB), on their own or against SPY or small caps. While they hold up (above their 1-12 month average, positive return, or near their high), hold stocks, tech, small caps, consumer, financials or 2x ETFs; once they roll over, wait in Treasuries, gold, staples, utilities or cash | sprint 20 new category: signal=ITB, base=SPY, mode=ret, n=252, thr=-0.1, confirm=1, risk_on=QLD, risk_off=SHY, trend=0, freq=W.
Why it might work: housing is the most interest-rate-sensitive part of the economy and turns down first: residential investment led 8 of 10 US recessions by several quarters, and homebuilder stocks price that turn (they peaked in 2005, two years before the 2007 market top), so their weakness is an early, economically grounded warning that a slower price trend on the index itself misses.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 240374
    family = "housing_lead_regime"
    description = "Watch homebuilder stocks (ITB or XHB), on their own or against SPY or small caps. While they hold up (above their 1-12 month average, positive return, or near their high), hold stocks, tech, small caps, consumer, financials or 2x ETFs; once they roll over, wait in Treasuries, gold, staples, utilities or cash | sprint 20 new category: signal=ITB, base=SPY, mode=ret, n=252, thr=-0.1, confirm=1, risk_on=QLD, risk_off=SHY, trend=0, freq=W."
    source = "Leamer, 'Housing IS the Business Cycle' (NBER w13428, Jackson Hole 2007) https://www.nber.org/papers/w13428"
    symbols = ["ITB", "SPY", "QLD", "SHY"]
    trade_symbols = ["QLD", "SHY"]
    params = {'signal': 'ITB', 'base': 'SPY', 'mode': 'ret', 'n': 252, 'thr': -0.1, 'confirm': 1, 'risk_on': 'QLD', 'risk_off': 'SHY', 'trend': 0, 'freq': 'W'}
    overlays = []
