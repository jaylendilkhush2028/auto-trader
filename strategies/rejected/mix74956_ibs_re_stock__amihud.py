"""Backlog idea #74956 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix50738_ibs_reversion; auto57521_stock_bond_corr_regime; sp6_amihud_regime_67790.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74956
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix50738_ibs_reversion; auto57521_stock_bond_corr_regime; sp6_amihud_regime_67790."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "IEF", "QLD", "SPY", "TLT", "IWM", "UPRO"]
    trade_symbols = ["TQQQ", "QQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.84, 'max_hold': 9, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 6, 'trend': 600}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT', 'TQQQ']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
