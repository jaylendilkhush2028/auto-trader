"""Backlog idea #76305 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp2_anchor_52w_38041; ix54717_correlation_regime; auto57737_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76305
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp2_anchor_52w_38041; ix54717_correlation_regime; auto57737_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "LQD", "QQQ", "SHY", "DIA", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "SHY"]
    params = {'parts': [{'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'window': 252, 'hist': 'all', 'beta': 0.0, 'mode': 'rank', 'freq': 'D', 'lookback': 756, 'q': 0.4}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.9, 'trend': 60, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'DIA', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 43, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
