"""Backlog idea #1258 (breadth_scaled). Generated from research/backlog.jsonl.

SPY weight = share of countries above their 200-day (in quarter steps), the rest in IEF on  | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1258
    family = "breadth_scaled"
    description = "SPY weight = share of countries above their 200-day (in quarter steps), the rest in IEF on  | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility)."
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200}
    overlays = ['market_trend', 'crash_vol', 'vol_target']
