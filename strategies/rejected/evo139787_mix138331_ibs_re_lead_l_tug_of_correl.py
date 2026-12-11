"""Backlog idea #139787 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: auto57370_ibs_reversion; auto53483_lead_lag; sp11_tug_of_war_regime_133032; auto53494_correlation_regime | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 139787
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: auto57370_ibs_reversion; auto53483_lead_lag; sp11_tug_of_war_regime_133032; auto53494_correlation_regime | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "QQQ", "SHY", "SPY", "TLT", "IEF", "DIA", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.131, 'exit': 0.99, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'tug_of_war_regime', 'symbols': ['DIA', 'QQQ', 'GLD'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 42, 'mode': 'smi', 'ma': 200, 'thr': 0.0, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 5, 'lookback': 126, 'q': 0.7, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = ['market_trend']
