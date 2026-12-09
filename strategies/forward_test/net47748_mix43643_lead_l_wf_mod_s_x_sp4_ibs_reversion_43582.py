"""Backlog idea #47748 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix43643_lead_l_wf_mod_stock_ and sp4_ibs_reversion_43582 | network link: their monthly returns correlate +0.19, estimated blend Sharpe 2.03.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47748
    family = "blend"
    description = "Equal-risk blend of mix43643_lead_l_wf_mod_stock_ and sp4_ibs_reversion_43582 | network link: their monthly returns correlate +0.19, estimated blend Sharpe 2.03."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "TLT", "SPY", "SHY", "QLD", "SMH", "IEF", "XLK"]
    trade_symbols = ["QLD", "SHY", "SMH", "QQQ", "IEF", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'random_forest', 'refit': 132}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'QLD'], 'params': {'eq': 'QLD', 'bond': 'IEF', 'n': 15, 'trend': 300}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'SPY'], 'params': {'entry': 0.18, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK']}], 'risk_parity': True}
    overlays = []
