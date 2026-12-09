"""Backlog idea #49446 (blend). Generated from research/backlog.jsonl.

ibs_reversion | sprint 4 (mean_reversion) variation: exit 0.8 -> 0.64; exit 0.64 -> 0.96 | mutation: blend with evo38554_evo30007_sp1_lead_lag_21604 (equal weight).
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 49446
    family = "blend"
    description = "ibs_reversion | sprint 4 (mean_reversion) variation: exit 0.8 -> 0.64; exit 0.64 -> 0.96 | mutation: blend with evo38554_evo30007_sp1_lead_lag_21604 (equal weight)."
    source = "Sprint 1 variation of tested idea lap_c976c8f2868c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ", "SPY", "HYG", "XLK", "IEF", "SHY", "QQQ"]
    trade_symbols = ["TQQQ", "QQQ", "IEF", "XLK"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.125, 'exit': 0.96, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
