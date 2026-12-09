"""Backlog idea #38660 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix31544_correlation_regime; sp1_lead_lag_22710; sp1_ibs_reversion_21403; sp1_ratio_regime_22012.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38660
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix31544_correlation_regime; sp1_lead_lag_22710; sp1_ibs_reversion_21403; sp1_ratio_regime_22012."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IWM", "SHY", "LQD", "QQQ", "IEF", "TQQQ", "SPY", "GLD", "UPRO"]
    trade_symbols = ["IWM", "SHY", "TQQQ", "IEF", "XLK", "UPRO"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'IWM', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'IWM', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.75, 'trend': 160, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['IWM', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'max_hold': 6, 'exit': 0.99}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'UPRO', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 250, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': False}
    overlays = []
