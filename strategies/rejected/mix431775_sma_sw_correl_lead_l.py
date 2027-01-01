"""Backlog idea #431775 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix372843_sma_switch; ix376435_correlation_regime; ix378224_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431775
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix372843_sma_switch; ix376435_correlation_regime; ix378224_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "QLD", "GLD", "DIA", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "LQD", "TLT", "SHY", "IEF", "TQQQ"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'GLD', 'DIA'], 'params': {'on': 'QQQ', 'n': 240, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 15, 'lookback': 403, 'q': 0.7, 'trend': 150, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 110, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
