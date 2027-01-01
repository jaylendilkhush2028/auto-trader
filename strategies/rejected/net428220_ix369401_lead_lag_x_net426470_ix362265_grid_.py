"""Backlog idea #428220 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ix369401_lead_lag and net426470_ix362265_grid_ladder_x_mix139839_ratio__ibs_re | network link: their monthly returns correlate +0.14, estimated blend Sharpe 1.96.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428220
    family = "blend"
    description = "Equal-risk blend of ix369401_lead_lag and net426470_ix362265_grid_ladder_x_mix139839_ratio__ibs_re | network link: their monthly returns correlate +0.14, estimated blend Sharpe 1.96."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "GLD", "TQQQ", "XLI", "XLU", "IEF", "TLT", "XLK"]
    trade_symbols = ["QQQ", "SHY", "TQQQ", "TLT", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'LQD', 'n': 81, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'grid_ladder', 'symbols': ['TQQQ', 'SPY'], 'params': {'step': 0.01, 'levels': 6, 'n': 25}, 'overlays': ['vol_target', 'market_trend'], 'trade_symbols': ['TQQQ']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.792, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
