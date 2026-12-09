"""Backlog idea #39599 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22720; evo13456_g_ratio_xli_xlu_50_qld_ief; sp1_correlation_regime_27897.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39599
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22720; evo13456_g_ratio_xli_xlu_50_qld_ief; sp1_correlation_regime_27897."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "XLK", "SHY", "TQQQ", "XLI", "XLU", "QLD", "IEF", "SPY", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "IEF", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XHB', 'XLK', 'SHY', 'TQQQ'], 'params': {'leader': 'XHB', 'n': 202, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QLD', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 15, 'lookback': 252, 'q': 0.75, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': False}
    overlays = []
