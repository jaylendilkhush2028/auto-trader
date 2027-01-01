"""Backlog idea #430113 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix371206_amihud_regime; g_lead_lqd_20_qld_shy; ix372906_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430113
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix371206_amihud_regime; g_lead_lqd_20_qld_shy; ix372906_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "GLD", "QLD", "SHY", "LQD", "XLK", "TLT"]
    trade_symbols = ["QLD", "SHY", "XLK", "TLT", "GLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'GLD', 'QLD', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 5, 'lookback': 76, 'q': 0.9, 'mode': 'avoid', 'trend': 200, 'freq': 'D'}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'GLD'], 'params': {'eq': 'XLK', 'bond': 'GLD', 'n': 6, 'trend': 225}, 'overlays': ['market_trend'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
