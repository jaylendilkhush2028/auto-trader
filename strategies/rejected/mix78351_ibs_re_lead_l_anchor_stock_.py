"""Backlog idea #78351 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix56445_ibs_reversion; sp1_lead_lag_22421; sp2_anchor_52w_38041; ix77776_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78351
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix56445_ibs_reversion; sp1_lead_lag_22421; sp2_anchor_52w_38041; ix77776_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "XLK", "IEF", "SPY", "GLD", "IWM", "QQQ", "TLT"]
    trade_symbols = ["TQQQ", "GLD", "QQQ", "IEF", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 6, 'trend': 0}, 'overlays': ['time_exit', 'scale_out'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'window': 252, 'hist': 'all', 'beta': 0.0, 'mode': 'rank', 'freq': 'D', 'lookback': 756, 'q': 0.4}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 150}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
