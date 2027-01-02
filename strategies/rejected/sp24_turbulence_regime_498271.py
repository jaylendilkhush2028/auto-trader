"""Backlog idea #500508 (turbulence_regime). Generated from research/backlog.jsonl.

Score every day by how unusual the moves of a group of ETFs were together (sizes AND the way they moved against each other) compared with the past 6 months to 3 years. When the score stays unusually high, wait in Treasuries, gold, staples, utilities or cash; go back to stocks, tech, small caps or 2x/3x ETFs once it calms down | sprint 24 new category: lookback=756, smooth=10, rank_n=504, off_q=0.75, on_q=0.45, risk_on=TQQQ, risk_off=XLP, trend=0, freq=W; overlays ['vol_target'].
Why it might work: turbulence catches broken relationships between assets that plain volatility misses, it tends to persist for weeks, and risky assets earn much less per unit of risk while it is high, so stepping aside after it appears can still help.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500508
    family = "turbulence_regime"
    description = "Score every day by how unusual the moves of a group of ETFs were together (sizes AND the way they moved against each other) compared with the past 6 months to 3 years. When the score stays unusually high, wait in Treasuries, gold, staples, utilities or cash; go back to stocks, tech, small caps or 2x/3x ETFs once it calms down | sprint 24 new category: lookback=756, smooth=10, rank_n=504, off_q=0.75, on_q=0.45, risk_on=TQQQ, risk_off=XLP, trend=0, freq=W; overlays ['vol_target']."
    source = "Kritzman & Li, 'Skulls, Financial Turbulence, and Risk Management' (Financial Analysts Journal 2010) https://rpc.cfainstitute.org/research/financial-analysts-journal/2010/skulls-financial-turbulence-and-risk-management"
    symbols = ["SPY", "IWM", "HYG", "LQD", "TLT", "TQQQ", "XLP"]
    trade_symbols = ["TQQQ", "XLP"]
    params = {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 756, 'smooth': 10, 'rank_n': 504, 'off_q': 0.75, 'on_q': 0.45, 'risk_on': 'TQQQ', 'risk_off': 'XLP', 'trend': 0, 'freq': 'W'}
    overlays = ['vol_target']
