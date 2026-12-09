"""Backlog idea #43561 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_21202; sp3_protective_aa_42080; auto14098_lead_lag; sp1_ratio_regime_22437.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43561
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_21202; sp3_protective_aa_42080; auto14098_lead_lag; sp1_ratio_regime_22437."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "SPY", "GLD", "HYG", "QLD", "XLI", "XLU", "TLT"]
    trade_symbols = ["TQQQ", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "GLD", "QLD", "SHY", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.105, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY', 'SPY', 'GLD'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 3, 'protection': 0, 'n': 126}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'QLD'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'TLT']}], 'risk_parity': True}
    overlays = []
