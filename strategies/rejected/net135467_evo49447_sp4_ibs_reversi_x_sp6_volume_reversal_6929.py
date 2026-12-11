"""Backlog idea #135467 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo49447_sp4_ibs_reversion_43738 and sp6_volume_reversal_69290 | network link: their monthly returns correlate -0.10, estimated blend Sharpe 2.24.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135467
    family = "blend"
    description = "Equal-risk blend of evo49447_sp4_ibs_reversion_43738 and sp6_volume_reversal_69290 | network link: their monthly returns correlate -0.10, estimated blend Sharpe 2.24."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["TQQQ", "SPY", "HYG", "XLK", "IEF", "SHY", "QQQ"]
    trade_symbols = ["TQQQ", "QQQ", "IEF", "XLK", "SPY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.125, 'exit': 0.96, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['SPY', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'SPY', 'risk_off': 'IEF', 'k': 3, 'vol_n': 50, 'hi': 1.5, 'lo': 0.9, 'move': 0.02, 'mode': 'dip', 'hold': 5, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': True}
    overlays = []
