"""Backlog idea #428320 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp14_correlation_regime_167345; g_lead_lqd_63_qld_shy; ix367566_trend_and_vol.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428320
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp14_correlation_regime_167345; g_lead_lqd_63_qld_shy; ix367566_trend_and_vol."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO", "GLD", "DIA", "TQQQ", "LQD", "QLD", "SHY"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "SHY", "SPY", "XLK"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO', 'GLD', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 126, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 400, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'atr_filter'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
