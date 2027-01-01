"""Backlog idea #429988 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ix372885_grid_ladder and net209768_evo47667_mix45814_lead_l_x_sp10_ratio_regime_118572 | network link: their monthly returns correlate +0.10, estimated blend Sharpe 1.88.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 429988
    family = "blend"
    description = "Equal-risk blend of ix372885_grid_ladder and net209768_evo47667_mix45814_lead_l_x_sp10_ratio_regime_118572 | network link: their monthly returns correlate +0.10, estimated blend Sharpe 1.88."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "HYG", "XLK", "IEF", "TQQQ", "SMH", "XLI", "XLU", "QQQ", "GLD"]
    trade_symbols = ["SPY", "XLK", "IEF", "SMH", "QQQ"]
    params = {'parts': [{'family': 'grid_ladder', 'symbols': ['SPY'], 'params': {'step': 0.009}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'GLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 120, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
