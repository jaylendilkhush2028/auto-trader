"""Backlog idea #29910 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: evo9321_g_sbcorr_qqq_tlt_21_100; auto13769_sma_switch; evo1968_evo1928_evo1864_ibs_plain_idx; g_lead_hyg_40_spy_tlt.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29910
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: evo9321_g_sbcorr_qqq_tlt_21_100; auto13769_sma_switch; evo1968_evo1928_evo1864_ibs_plain_idx; g_lead_hyg_40_spy_tlt."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "IEF", "SSO", "HYG", "SPY"]
    trade_symbols = ["QQQ", "TLT", "SSO", "SPY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 100}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'IEF', 'TLT', 'SSO'], 'params': {'on': 'QQQ', 'n': 500, 'risk_on': ['SSO'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}], 'risk_parity': True}
    overlays = []
