"""Backlog idea #469950 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo336165_mix142998_lead_l_ratio__ibs_re and ix446457_volume_reversal | network link: their monthly returns correlate +0.21, estimated blend Sharpe 2.00.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 469950
    family = "blend"
    description = "Equal-risk blend of evo336165_mix142998_lead_l_ratio__ibs_re and ix446457_volume_reversal | network link: their monthly returns correlate +0.21, estimated blend Sharpe 2.00."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "SHY", "XLI", "XLU", "TLT", "SPY", "TQQQ", "SMH"]
    trade_symbols = ["QQQ", "IEF", "SPY", "TLT", "TQQQ", "SMH", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 124, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['SPY', 'SMH', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'SHY', 'k': 10, 'vol_n': 50, 'hi': 1.2, 'lo': 0.7, 'move': 0.005, 'mode': 'filter', 'hold': 5, 'trend': 0, 'freq': 'D'}, 'overlays': ['vol_target', 'breakeven'], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': True}
    overlays = []
