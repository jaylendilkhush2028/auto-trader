"""Backlog idea #434662 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp17_correlation_regime_202509; ix369413_ibs_reversion; ix367627_dollar_cycle_regime; ix369334_amihud_regime | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434662
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp17_correlation_regime_202509; ix369413_ibs_reversion; ix367627_dollar_cycle_regime; ix369334_amihud_regime | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "GLD", "TLT", "SPY", "TQQQ", "QLD", "UUP", "DIA", "SSO"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "XLK", "SPY", "SSO", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'GLD', 'TLT', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 70, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': ['breakeven', 'market_trend'], 'trade_symbols': None}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'XLK', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'XLK', 'risk_off': 'SPY', 'n': 252, 'signal': 'ma', 'thr': 0.016, 'ma': 100, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'SPY']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'IEF', 'SSO'], 'params': {'gauge': 'DIA', 'risk_on': 'SSO', 'risk_off': 'IEF', 'n': 63, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': True}
    overlays = ['crash_vol']
