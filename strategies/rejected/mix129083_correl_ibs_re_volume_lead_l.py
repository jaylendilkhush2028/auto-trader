"""Backlog idea #129083 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp8_correlation_regime_91373; auto57370_ibs_reversion; sp6_volume_reversal_68839; sp1_lead_lag_22483.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 129083
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp8_correlation_regime_91373; auto57370_ibs_reversion; sp6_volume_reversal_68839; sp1_lead_lag_22483."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "TLT", "SPY", "SHY", "GLD", "TQQQ", "QQQ", "HYG", "IEF"]
    trade_symbols = ["TQQQ", "GLD", "XLK", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT', 'SPY', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 21, 'lookback': 315, 'q': 0.99, 'trend': 100, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.131, 'exit': 0.99, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'XLK'], 'params': {'gauge': 'QQQ', 'risk_on': 'XLK', 'risk_off': 'cash', 'k': 2, 'vol_n': 200, 'hi': 1.75, 'lo': 0.7, 'move': 0.0, 'mode': 'filter', 'hold': 1, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 90, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
