"""Backlog idea #126838 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_xly_20_upro_shy; auto57440_correlation_regime; sp6_volume_reversal_68686; sp1_ibs_reversion_19404.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 126838
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_xly_20_upro_shy; auto57440_correlation_regime; sp6_volume_reversal_68686; sp1_ibs_reversion_19404."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLY", "UPRO", "SHY", "XLK", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "SPY", "TQQQ", "TLT", "QQQ", "GLD"]
    trade_symbols = ["UPRO", "SHY", "TQQQ", "TLT", "XLK", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLY', 'UPRO', 'SHY'], 'params': {'leader': 'XLY', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 13, 'lookback': 32, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'XLK', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'XLK', 'risk_off': 'GLD', 'k': 5, 'vol_n': 200, 'hi': 2.0, 'lo': 0.7, 'move': 0.02, 'mode': 'filter', 'hold': 3, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
