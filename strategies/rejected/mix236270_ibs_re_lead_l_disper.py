"""Backlog idea #236270 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; g_lead_hyg_20_upro_ief; sp11_dispersion_rotation_132896.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236270
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp10_ibs_reversion_115959; g_lead_hyg_20_upro_ief; sp11_dispersion_rotation_132896."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "UPRO", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY"]
    trade_symbols = ["TQQQ", "UPRO", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'SHY', 'disp_n': 32, 'lookback': 1260, 'q': 0.3, 'mom_n': 126, 'skip': 3, 'top_k': 4, 'high_mode': 'reversal', 'rev_n': 756, 'freq': 'M'}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}], 'risk_parity': False}
    overlays = []
