"""Backlog idea #428336 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix371072_semivariance_regime; ix367710_sma_switch.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428336
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix371072_semivariance_regime; ix367710_sma_switch."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "SSO", "QQQ", "TLT", "SPY", "IEF", "GLD", "SHY", "TQQQ"]
    trade_symbols = ["SSO", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'semivariance_regime', 'symbols': ['DIA', 'SSO'], 'params': {'gauge': 'DIA', 'risk_on': 'SSO', 'risk_off': 'cash', 'n': 5, 'lookback': 806, 'q': 0.8, 'mode': 'switch', 'target': 0.2, 'trend': 0, 'freq': 'D'}, 'overlays': ['breakeven'], 'trade_symbols': ['SSO']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'GLD', 'SHY', 'TQQQ'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['scale_out'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
