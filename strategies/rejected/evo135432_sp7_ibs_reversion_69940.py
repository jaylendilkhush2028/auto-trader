"""Backlog idea #135432 (blend). Generated from research/backlog.jsonl.

ibs_reversion | sprint 7 (mean_reversion) variation: add overlay market_trend; exit 0.8 -> 0.99 | mutation: blend with mix83547_ibs_re_lead_l (equal weight).
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135432
    family = "blend"
    description = "ibs_reversion | sprint 7 (mean_reversion) variation: add overlay market_trend; exit 0.8 -> 0.99 | mutation: blend with mix83547_ibs_re_lead_l (equal weight)."
    source = "Sprint 7 variation of tested idea lap_c976c8f2868c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ", "SPY", "QLD", "HYG", "QQQ", "IEF"]
    trade_symbols = ["TQQQ", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.1, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
