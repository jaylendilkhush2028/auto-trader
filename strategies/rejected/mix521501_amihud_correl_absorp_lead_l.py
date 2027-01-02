"""Backlog idea #521501 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: auto490006_amihud_regime; ix429360_correlation_regime; sp25_absorption_regime_517309; g_lead_xhb_20_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521501
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: auto490006_amihud_regime; ix429360_correlation_regime; sp25_absorption_regime_517309; g_lead_xhb_20_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY", "EFA", "EEM", "SSO", "SHY", "XHB"]
    trade_symbols = ["TQQQ", "GLD", "IEF", "SSO", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 10}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'absorption_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'SSO', 'SHY'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'n': 126, 'top': 1, 'fast': 21, 'slow': 252, 'enter': 0.75, 'exit': -1.0, 'risk_on': 'SSO', 'risk_off': 'SHY', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'lead_lag', 'symbols': ['XHB', 'TQQQ', 'IEF'], 'params': {'leader': 'XHB', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
