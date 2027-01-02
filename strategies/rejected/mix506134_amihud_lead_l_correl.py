"""Backlog idea #506134 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto486227_amihud_regime; g_lead_lqd_20_tqqq_shy; evo493733_auto486348_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 506134
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto486227_amihud_regime; g_lead_lqd_20_tqqq_shy; evo493733_auto486348_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "TQQQ", "LQD", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "GLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 19, 'freq': 'W', 'fast': 3}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
