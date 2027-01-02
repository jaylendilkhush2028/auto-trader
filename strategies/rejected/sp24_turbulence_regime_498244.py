"""Backlog idea #500481 (turbulence_regime). Generated from research/backlog.jsonl.

Score every day by how unusual the moves of a group of ETFs were together (sizes AND the way they moved against each other) compared with the past 6 months to 3 years. When the score stays unusually high, wait in Treasuries, gold, staples, utilities or cash; go back to stocks, tech, small caps or 2x/3x ETFs once it calms down | sprint 24 new category: lookback=252, smooth=5, rank_n=756, off_q=0.7, on_q=0.5, risk_on=XLK, risk_off=SHY, trend=0, freq=D; overlays ['vol_target'].
Why it might work: turbulence catches broken relationships between assets that plain volatility misses, it tends to persist for weeks, and risky assets earn much less per unit of risk while it is high, so stepping aside after it appears can still help.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500481
    family = "turbulence_regime"
    description = "Score every day by how unusual the moves of a group of ETFs were together (sizes AND the way they moved against each other) compared with the past 6 months to 3 years. When the score stays unusually high, wait in Treasuries, gold, staples, utilities or cash; go back to stocks, tech, small caps or 2x/3x ETFs once it calms down | sprint 24 new category: lookback=252, smooth=5, rank_n=756, off_q=0.7, on_q=0.5, risk_on=XLK, risk_off=SHY, trend=0, freq=D; overlays ['vol_target']."
    source = "Kritzman & Li, 'Skulls, Financial Turbulence, and Risk Management' (Financial Analysts Journal 2010) https://rpc.cfainstitute.org/research/financial-analysts-journal/2010/skulls-financial-turbulence-and-risk-management"
    symbols = ["SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "XLK", "SHY"]
    trade_symbols = ["XLK", "SHY"]
    params = {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'lookback': 252, 'smooth': 5, 'rank_n': 756, 'off_q': 0.7, 'on_q': 0.5, 'risk_on': 'XLK', 'risk_off': 'SHY', 'trend': 0, 'freq': 'D'}
    overlays = ['vol_target']
