"""Backlog idea #83651 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp5_amihud_regime_51178; sp6_sma_switch_62438; auto57570_lead_lag; sp1_ibs_reversion_20290.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83651
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp5_amihud_regime_51178; sp6_sma_switch_62438; auto57570_lead_lag; sp1_ibs_reversion_20290."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "TLT", "QQQ", "QLD", "GLD", "SPY", "HYG", "XLK", "IEF", "TQQQ"]
    trade_symbols = ["UPRO", "TLT", "QQQ", "GLD", "TQQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'n': 240, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
