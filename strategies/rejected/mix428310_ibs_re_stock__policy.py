"""Backlog idea #428310 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp16_ibs_reversion_188374; ix369374_stock_bond_corr_regime; ix367579_policy_stance_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428310
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp16_ibs_reversion_188374; ix369374_stock_bond_corr_regime; ix367579_policy_stance_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "IEF", "QLD", "SPY", "SHY", "BIL", "GLD"]
    trade_symbols = ["TQQQ", "QQQ", "SHY", "QLD", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD', 'SPY', 'SHY'], 'params': {'eq': 'QLD', 'bond': 'SHY', 'n': 10, 'trend': 150}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'SHY', 'QLD']}, {'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'IEF', 'QLD', 'GLD'], 'params': {'gauge': 'both', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 63, 'signal': 'pct', 'thr': 0.4, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
