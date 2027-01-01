"""Backlog idea #431753 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo29942_evo16729_mix13583_lead_l_ibs_re and ix374804_dispersion_rotation | network link: their monthly returns correlate +0.13, estimated blend Sharpe 1.95.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431753
    family = "blend"
    description = "Equal-risk blend of evo29942_evo16729_mix13583_lead_l_ibs_re and ix374804_dispersion_rotation | network link: their monthly returns correlate +0.13, estimated blend Sharpe 1.95."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "XLK", "TLT", "QQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "TLT", "QQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'disp_n': 75, 'lookback': 630, 'q': 0.3, 'mom_n': 126, 'skip': 1, 'top_k': 5, 'high_mode': 'reversal', 'rev_n': 504, 'freq': 'M'}, 'overlays': ['scale_out', 'market_trend'], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}], 'risk_parity': True}
    overlays = []
