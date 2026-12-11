"""Backlog idea #240570 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp12_sma_switch_143048; sp10_ibs_reversion_115959; g_breadth_style_200_50_tqqq_shy; g_ratio_smh_spy_200_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 240570
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp12_sma_switch_143048; sp10_ibs_reversion_115959; g_breadth_style_200_50_tqqq_shy; g_ratio_smh_spy_200_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "SHY", "TLT", "GLD", "IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "SMH", "QLD"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "SHY", "QLD"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'SHY', 'TLT', 'GLD'], 'params': {'on': 'QQQ', 'n': 198, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'QLD', 'SHY'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
