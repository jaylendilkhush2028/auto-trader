"""Backlog idea #81848 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp4_ibs_reversion_43702; sp6_sma_switch_62174; ix43774_lead_lag; ix77776_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81848
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp4_ibs_reversion_43702; sp6_sma_switch_62174; ix43774_lead_lag; ix77776_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "GLD", "IEF", "SHY", "LQD", "QQQ", "TLT"]
    trade_symbols = ["TQQQ", "GLD", "SHY", "QQQ", "IEF", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 4, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'GLD', 'IEF', 'SHY'], 'params': {'on': 'SPY', 'n': 100, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 4, 'trend': 150}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
