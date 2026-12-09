"""Backlog idea #45733 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp3_seasonal_switch_42859; evo13493_g_ratio_xli_xlu_50_tqqq_shy; sp1_lead_lag_23868; ix38973_breadth_scaled.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45733
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp3_seasonal_switch_42859; evo13493_g_ratio_xli_xlu_50_tqqq_shy; sp1_lead_lag_23868; ix38973_breadth_scaled."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "IEF", "SPY", "XLI", "XLU", "TQQQ", "SHY", "HYG", "XLK", "GLD", "QLD", "IWD", "IWF", "IWN", "IWO", "MDY"]
    trade_symbols = ["QQQ", "IEF", "TQQQ", "SHY", "QLD", "GLD"]
    params = {'parts': [{'family': 'seasonal_switch', 'symbols': ['QQQ', 'IEF', 'SPY'], 'params': {'risky': ['QQQ'], 'safe': ['IEF'], 'months': [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]}, 'overlays': ['atr_filter', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'SHY', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'GLD', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 250, 'target': 'TQQQ', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
