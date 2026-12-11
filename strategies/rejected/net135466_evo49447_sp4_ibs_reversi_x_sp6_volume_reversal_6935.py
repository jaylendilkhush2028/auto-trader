"""Backlog idea #135466 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo49447_sp4_ibs_reversion_43738 and sp6_volume_reversal_69350 | network link: their monthly returns correlate -0.04, estimated blend Sharpe 2.35.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135466
    family = "blend"
    description = "Equal-risk blend of evo49447_sp4_ibs_reversion_43738 and sp6_volume_reversal_69350 | network link: their monthly returns correlate -0.04, estimated blend Sharpe 2.35."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["TQQQ", "SPY", "HYG", "XLK", "IEF", "SHY", "QQQ", "IWM"]
    trade_symbols = ["TQQQ", "QQQ", "IEF", "XLK", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.125, 'exit': 0.96, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['IWM', 'XLK', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'XLK', 'risk_off': 'SHY', 'k': 10, 'vol_n': 20, 'hi': 1.5, 'lo': 0.7, 'move': 0.0, 'mode': 'dip', 'hold': 2, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': True}
    overlays = []
