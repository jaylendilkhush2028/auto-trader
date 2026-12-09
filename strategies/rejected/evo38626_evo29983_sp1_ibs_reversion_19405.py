"""Backlog idea #38626 (blend). Generated from research/backlog.jsonl.

ibs_reversion | sprint 1 (mean_reversion) variation: exit 0.7 -> 0.875; entry 0.225 -> 0.158 | mutation: add overlay (sized to 10% target volatility) | mutation: blend with evo30007_sp1_lead_lag_21604 (equal weight).
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38626
    family = "blend"
    description = "ibs_reversion | sprint 1 (mean_reversion) variation: exit 0.7 -> 0.875; entry 0.225 -> 0.158 | mutation: add overlay (sized to 10% target volatility) | mutation: blend with evo30007_sp1_lead_lag_21604 (equal weight)."
    source = "Sprint 1 variation of tested idea lap_a47621d0809b_ibs_reversion (rule: ibs_reversion)"
    symbols = ["XLK", "HYG", "IEF", "SHY", "QQQ"]
    trade_symbols = ["XLK", "QQQ", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.158, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
