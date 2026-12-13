"""Backlog idea #330520 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo49447_sp4_ibs_reversion_43738 and sp18_amihud_regime_215822 | network link: their monthly returns correlate +0.19, estimated blend Sharpe 2.23.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 330520
    family = "blend"
    description = "Equal-risk blend of evo49447_sp4_ibs_reversion_43738 and sp18_amihud_regime_215822 | network link: their monthly returns correlate +0.19, estimated blend Sharpe 2.23."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["TQQQ", "SPY", "HYG", "XLK", "IEF", "SHY", "QQQ", "IWM", "SMH", "GLD"]
    trade_symbols = ["TQQQ", "QQQ", "IEF", "XLK", "SMH", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.125, 'exit': 0.96, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 42, 'lookback': 202, 'q': 0.3, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 2}, 'overlays': ['scale_out'], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
