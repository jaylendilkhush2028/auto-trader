"""Backlog idea #407058 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ix111897_lead_lag and net405290_ix110145_trend_and_vol_x_lap_d16014f54375_blend | network link: their monthly returns correlate +0.28, estimated blend Sharpe 2.04.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 407058
    family = "blend"
    description = "Equal-risk blend of ix111897_lead_lag and net405290_ix110145_trend_and_vol_x_lap_d16014f54375_blend | network link: their monthly returns correlate +0.28, estimated blend Sharpe 2.04."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLU", "UPRO", "SHY", "IEF", "XLK", "SPY", "QQQ", "GLD", "TLT"]
    trade_symbols = ["UPRO", "IEF", "QQQ", "GLD", "XLK", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'UPRO', 'SHY', 'IEF', 'XLK', 'SPY'], 'params': {'leader': 'XLU', 'n': 32, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': ['crash_vol', 'atr_filter'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD'], 'params': {'on': 'QQQ', 'trend': 400, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 403}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
