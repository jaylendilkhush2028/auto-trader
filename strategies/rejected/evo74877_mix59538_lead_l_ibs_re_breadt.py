"""Backlog idea #74877 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22882; sp1_ibs_reversion_20804; sp2_breadth_regime_33676 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74877
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22882; sp1_ibs_reversion_20804; sp2_breadth_regime_33676 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "QLD", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF", "GLD"]
    trade_symbols = ["QLD", "SHY", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'QLD'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = ['market_trend']
