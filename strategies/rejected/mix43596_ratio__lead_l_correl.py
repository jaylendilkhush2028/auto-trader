"""Backlog idea #43596 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: evo13455_g_ratio_xli_xlu_50_qld_ief; sp1_lead_lag_22693; sp1_correlation_regime_29594.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43596
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: evo13455_g_ratio_xli_xlu_50_qld_ief; sp1_lead_lag_22693; sp1_correlation_regime_29594."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QLD", "IEF", "SPY", "HYG", "QQQ", "XLK", "UPRO", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB"]
    trade_symbols = ["QLD", "IEF", "UPRO"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QLD', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'XLK', 'UPRO'], 'params': {'leader': 'HYG', 'n': 102, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 30, 'lookback': 126, 'q': 0.7, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
