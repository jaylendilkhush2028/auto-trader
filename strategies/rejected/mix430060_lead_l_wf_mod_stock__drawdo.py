"""Backlog idea #430060 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_63_upro_shy; ix371171_wf_model; ix372906_stock_bond_corr_regime; g_ddc_tqqq_15_20.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430060
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_63_upro_shy; ix371171_wf_model; ix372906_stock_bond_corr_regime; g_ddc_tqqq_15_20."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "UPRO", "SHY", "XLK", "TLT", "GLD", "TQQQ"]
    trade_symbols = ["UPRO", "SHY", "XLK", "TLT", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'UPRO', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'wf_model', 'symbols': ['XLK'], 'params': {'model': 'elastic_net', 'refit': 101, 'thr': 0.44}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'GLD'], 'params': {'eq': 'XLK', 'bond': 'GLD', 'n': 6, 'trend': 225}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
