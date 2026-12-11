"""Backlog idea #236202 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_63_tqqq_shy; g_breadth_style_200_50_qld_ief; g_tsmom_tqqq_63_0_m; evo135435_sp7_ibs_reversion_69940.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236202
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_63_tqqq_shy; g_breadth_style_200_50_qld_ief; g_tsmom_tqqq_63_0_m; evo135435_sp7_ibs_reversion_69940."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "SHY", "IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "QLD", "IEF"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'QLD', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'tsmom', 'symbols': ['TQQQ'], 'params': {'n': 63, 'skip': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.15, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
