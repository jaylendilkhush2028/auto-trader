"""Backlog idea #30208 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_mom_sectors_plus_252_0_k1_w_abs; sp1_ibs_reversion_20273; sp1_lead_lag_22759.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30208
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_mom_sectors_plus_252_0_k1_w_abs; sp1_ibs_reversion_20273; sp1_lead_lag_22759."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH", "HYG", "TLT", "SPY", "IEF", "SSO"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SMH", "SSO", "IEF"]
    params = {'parts': [{'family': 'xs_momentum', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SMH'], 'params': {'n': 252, 'skip': 0, 'top_k': 1, 'freq': 'W', 'abs_filter': True}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'SSO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
