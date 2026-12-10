"""Backlog idea #114205 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp9_vol_of_vol_regime_106744; sp1_ibs_reversion_19699; ix43774_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114205
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp9_vol_of_vol_regime_106744; sp1_ibs_reversion_19699; ix43774_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IEF", "TQQQ", "LQD", "SHY"]
    trade_symbols = ["QQQ", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'vol_of_vol_regime', 'symbols': ['SPY', 'QQQ', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'IEF', 'vol_n': 5, 'vv_n': 21, 'kind': 'cv', 'lookback': 756, 'q': 0.85, 'mode': 'rising', 'target': 0.75, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.158, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
