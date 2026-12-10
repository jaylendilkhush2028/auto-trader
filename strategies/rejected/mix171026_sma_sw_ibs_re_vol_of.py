"""Backlog idea #171026 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp9_sma_switch_103177; sp1_ibs_reversion_19404; sp9_vol_of_vol_regime_106649.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 171026
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp9_sma_switch_103177; sp1_ibs_reversion_19404; sp9_vol_of_vol_regime_106649."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SHY", "SPY", "TQQQ", "QLD", "TLT", "IEF"]
    trade_symbols = ["QLD", "TLT", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'SHY', 'SPY', 'TQQQ', 'QLD', 'TLT'], 'params': {'on': 'QQQ', 'n': 180, 'risk_on': ['QLD'], 'risk_off': ['TLT']}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'vol_of_vol_regime', 'symbols': ['QQQ', 'TQQQ', 'IEF'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'vol_n': 10, 'vv_n': 21, 'kind': 'dlog', 'lookback': 252, 'q': 0.85, 'mode': 'rising', 'target': 1.25, 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
