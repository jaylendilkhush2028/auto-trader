"""Backlog idea #428221 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo29942_evo16729_mix13583_lead_l_ibs_re and ix369324_wf_model | network link: their monthly returns correlate +0.23, estimated blend Sharpe 1.95.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428221
    family = "blend"
    description = "Equal-risk blend of evo29942_evo16729_mix13583_lead_l_ibs_re and ix369324_wf_model | network link: their monthly returns correlate +0.23, estimated blend Sharpe 1.95."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "XLK", "TLT", "QQQ", "SMH", "SPY"]
    trade_symbols = ["XLK", "TLT", "QQQ", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['SMH', 'SPY'], 'params': {'model': 'random_forest', 'train': 500}, 'overlays': ['crash_vol', 'time_exit'], 'trade_symbols': ['SMH']}], 'risk_parity': True}
    overlays = []
