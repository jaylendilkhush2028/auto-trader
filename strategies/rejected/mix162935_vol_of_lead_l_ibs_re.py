"""Backlog idea #162935 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp9_vol_of_vol_regime_106649; g_lead_lqd_20_tqqq_shy; sp1_ibs_reversion_21058.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 162935
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp9_vol_of_vol_regime_106649; g_lead_lqd_20_tqqq_shy; sp1_ibs_reversion_21058."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "IEF", "LQD", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'vol_of_vol_regime', 'symbols': ['QQQ', 'TQQQ', 'IEF'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'vol_n': 10, 'vv_n': 21, 'kind': 'dlog', 'lookback': 252, 'q': 0.85, 'mode': 'rising', 'target': 1.25, 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
