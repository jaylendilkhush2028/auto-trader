"""Backlog idea #336231 (blend). Generated from research/backlog.jsonl.

Buy XLK when IBS < 0.2, sell when IBS > 0.7 or after 10 days | sprint 19 (mean_reversion) variation: add overlay vol_target; max_hold 10 -> 7 | mutation: blend with mix142998_lead_l_ratio__ibs_re (equal risk).
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 336231
    family = "blend"
    description = "Buy XLK when IBS < 0.2, sell when IBS > 0.7 or after 10 days | sprint 19 (mean_reversion) variation: add overlay vol_target; max_hold 10 -> 7 | mutation: blend with mix142998_lead_l_ratio__ibs_re (equal risk)."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["XLK", "LQD", "IEF", "QQQ", "SHY", "XLI", "XLU", "TLT", "SPY", "TQQQ"]
    trade_symbols = ["XLK", "QQQ", "IEF", "SPY", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 124, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
