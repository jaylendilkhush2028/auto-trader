"""Backlog idea #314330 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_33270ad87b7b_blend and mix312759_correl_metal_ | network link: their monthly returns correlate +0.17, estimated blend Sharpe 2.08.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 314330
    family = "blend"
    description = "Equal-risk blend of lap_33270ad87b7b_blend and mix312759_correl_metal_ | network link: their monthly returns correlate +0.17, estimated blend Sharpe 2.08."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "TLT", "SSO", "IAU", "SLV", "QLD"]
    trade_symbols = ["QQQ", "IEF", "SMH", "SSO", "QLD", "XLP"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TLT', 'SSO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'IEF', 'n': 15, 'lookback': 353, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'metal_fear_regime', 'symbols': ['IAU', 'SLV', 'QLD', 'XLP'], 'params': {'fear': 'IAU', 'industrial': 'SLV', 'n': 252, 'mode': 'trend', 'hi': 0.7, 'lo': 0.2, 'risk_on': 'QLD', 'risk_off': 'XLP', 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLP']}], 'risk_parity': True}
    overlays = []
