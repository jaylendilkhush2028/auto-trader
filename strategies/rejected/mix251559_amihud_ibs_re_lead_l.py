"""Backlog idea #251559 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp12_amihud_regime_146770; sp10_ibs_reversion_115959; g_lead_lqd_63_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 251559
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp12_amihud_regime_146770; sp10_ibs_reversion_115959; g_lead_lqd_63_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "TQQQ", "SPY", "LQD", "QLD", "SHY"]
    trade_symbols = ["TQQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TQQQ', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 21, 'lookback': 126, 'q': 0.64, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 2}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
