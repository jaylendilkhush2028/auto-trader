"""Backlog idea #139765 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_ibs_reversion_70850; auto57358_lead_lag; sp11_tug_of_war_regime_133009 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 139765
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_ibs_reversion_70850; auto57358_lead_lag; sp11_tug_of_war_regime_133009 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "HYG", "XLK", "IEF", "SPY", "XLY", "TQQQ", "DIA", "SMH"]
    trade_symbols = ["QQQ", "TQQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'exit': 0.64, 'max_hold': 10}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'XLY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'tug_of_war_regime', 'symbols': ['DIA', 'SMH'], 'params': {'gauge': 'DIA', 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 63, 'mode': 'smi', 'ma': 100, 'thr': 0.005, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH']}], 'risk_parity': False}
    overlays = ['crash_vol']
