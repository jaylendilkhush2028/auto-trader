"""Backlog idea #513244 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_dbc_20_tqqq_shy; sp24_dispersion_rotation_497299; g_ddc_qld_15_20.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513244
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_dbc_20_tqqq_shy; sp24_dispersion_rotation_497299; g_ddc_qld_15_20."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DBC", "TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "UPRO", "TLT", "QLD"]
    trade_symbols = ["TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['DBC', 'TQQQ', 'SHY'], 'params': {'leader': 'DBC', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': True}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'UPRO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'TLT', 'disp_n': 84, 'lookback': 252, 'q': 0.48, 'mom_n': 126, 'skip': 26, 'top_k': 3, 'high_mode': 'reversal', 'rev_n': 126, 'freq': 'M'}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}, {'family': 'drawdown_control', 'symbols': ['QLD'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
