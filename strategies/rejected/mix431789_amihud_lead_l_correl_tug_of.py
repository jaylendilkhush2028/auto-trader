"""Backlog idea #431789 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix378201_amihud_regime; g_lead_hyg_20_tqqq_shy; ix376475_correlation_regime; ix374776_tug_of_war_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431789
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix378201_amihud_regime; g_lead_hyg_20_tqqq_shy; ix376475_correlation_regime; ix374776_tug_of_war_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "SPY", "SHY", "QQQ", "HYG", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "IWM", "GLD", "TLT"]
    trade_symbols = ["QQQ", "SHY", "TQQQ", "QLD", "TLT"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['DIA', 'SPY', 'SHY', 'QQQ'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 945, 'q': 0.7, 'mode': 'rebound', 'trend': 100, 'freq': 'W', 'fast': 4}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 12, 'lookback': 315, 'q': 0.875, 'trend': 200, 'freq': 'W'}, 'overlays': ['breakeven'], 'trade_symbols': ['QLD']}, {'family': 'tug_of_war_regime', 'symbols': ['IWM', 'QQQ', 'GLD', 'SHY', 'QLD', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'TLT', 'n': 63, 'mode': 'divergence', 'ma': 200, 'thr': 0.0, 'trend': 50, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['QLD', 'TLT']}], 'risk_parity': True}
    overlays = []
