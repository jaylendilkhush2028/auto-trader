"""Backlog idea #428348 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_dbc_20_qld_shy; ix369366_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428348
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_dbc_20_qld_shy; ix369366_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DBC", "QLD", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF"]
    trade_symbols = ["QLD", "SHY", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['DBC', 'QLD', 'SHY'], 'params': {'leader': 'DBC', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': True}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 30, 'lookback': 126, 'q': 0.7, 'trend': 0, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
