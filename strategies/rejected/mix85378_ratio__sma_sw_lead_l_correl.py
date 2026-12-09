"""Backlog idea #85378 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ratio_xhb_spy_50_upro_ief; sp6_sma_switch_61836; sp1_lead_lag_22009; sp1_correlation_regime_29234.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85378
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ratio_xhb_spy_50_upro_ief; sp6_sma_switch_61836; sp1_lead_lag_22009; sp1_correlation_regime_29234."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "UPRO", "IEF", "QQQ", "GLD", "IWM", "TQQQ", "HYG", "XLK", "TLT", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "GLD", "TLT", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'UPRO', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY', 'IWM', 'TQQQ'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.7, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': False}
    overlays = []
