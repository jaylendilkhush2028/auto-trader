"""Backlog idea #428334 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix369461_tug_of_war_regime; ix369366_correlation_regime; ix369481_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428334
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix369461_tug_of_war_regime; ix369366_correlation_regime; ix369481_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "IEF", "SPY", "SSO"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "IEF", "SSO"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['IWM', 'TQQQ', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 63, 'mode': 'divergence', 'ma': 20, 'thr': 0.0, 'trend': 160, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 30, 'lookback': 126, 'q': 0.7, 'trend': 0, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'SSO'], 'params': {'gauge': 'IWM', 'risk_on': 'SSO', 'risk_off': 'cash', 'n': 42, 'lookback': 403, 'q': 0.85, 'mode': 'rebound', 'trend': 50, 'freq': 'D', 'fast': 4}, 'overlays': ['breakeven'], 'trade_symbols': ['SSO']}], 'risk_parity': True}
    overlays = []
