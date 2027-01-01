"""Backlog idea #428297 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix369401_lead_lag; sp16_ibs_reversion_187850; ix369305_protective_aa.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428297
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix369401_lead_lag; sp16_ibs_reversion_187850; ix369305_protective_aa."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "GLD", "TQQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TLT"]
    trade_symbols = ["QQQ", "SHY", "TQQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'LQD', 'n': 81, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'TLT', 'SHY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 4, 'protection': 2, 'n': 198}, 'overlays': ['market_trend'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
