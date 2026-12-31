"""Backlog idea #380592 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo314267_mix312759_correl_metal_ and lap_33270ad87b7b_blend | network link: their monthly returns correlate +0.20, estimated blend Sharpe 2.04.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 380592
    family = "blend"
    description = "Equal-risk blend of evo314267_mix312759_correl_metal_ and lap_33270ad87b7b_blend | network link: their monthly returns correlate +0.20, estimated blend Sharpe 2.04."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TLT", "SSO", "IEF", "IAU", "SLV", "QLD", "HYG", "QQQ", "SMH"]
    trade_symbols = ["SSO", "IEF", "QLD", "XLP", "QQQ", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TLT', 'SSO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'IEF', 'n': 15, 'lookback': 353, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'metal_fear_regime', 'symbols': ['IAU', 'SLV', 'QLD', 'XLP'], 'params': {'fear': 'IAU', 'industrial': 'SLV', 'n': 252, 'mode': 'trend', 'hi': 0.7, 'lo': 0.2, 'risk_on': 'QLD', 'risk_off': 'XLP', 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLP']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
