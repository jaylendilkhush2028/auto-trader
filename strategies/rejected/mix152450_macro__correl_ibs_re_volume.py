"""Backlog idea #152450 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp12_macro_momentum_regime_147076; auto57239_correlation_regime; sp1_ibs_reversion_21284; sp7_volume_reversal_73367.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152450
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp12_macro_momentum_regime_147076; auto57239_correlation_regime; sp1_ibs_reversion_21284; sp7_volume_reversal_73367."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLY", "XLU", "XLP", "HYG", "IEF", "SPY", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLB", "GLD", "TQQQ", "SHY", "IWM", "QQQ"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "GLD", "QQQ"]
    params = {'parts': [{'family': 'macro_momentum_regime', 'symbols': ['XLI', 'XLY', 'XLU', 'XLP', 'HYG', 'IEF', 'SPY', 'UPRO'], 'params': {'gauges': ['growth', 'credit', 'sentiment'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 63, 'thr': 0.3333, 'mode': 'switch', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.96}, 'overlays': [], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['IWM', 'XLK', 'IEF', 'QQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'IEF', 'k': 1, 'vol_n': 200, 'hi': 1.5, 'lo': 0.9, 'move': 0.01, 'mode': 'filter', 'hold': 1, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
