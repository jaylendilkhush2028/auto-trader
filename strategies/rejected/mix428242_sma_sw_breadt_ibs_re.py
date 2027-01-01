"""Backlog idea #428242 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix369358_sma_switch; g_breadth_multi_200_60_tqqq_shy; ix369413_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428242
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix369358_sma_switch; g_breadth_multi_200_60_tqqq_shy; ix369413_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "UPRO", "SHY", "IEF", "SPY", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "TQQQ", "QLD"]
    trade_symbols = ["QQQ", "IEF", "TQQQ", "SHY", "QLD"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'UPRO', 'SHY', 'IEF'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.6, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': ['breakeven', 'market_trend'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
