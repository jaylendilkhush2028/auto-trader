"""Backlog idea #439896 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix367734_policy_stance_regime; ix367626_correlation_regime; sp16_ibs_reversion_189023 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 439896
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix367734_policy_stance_regime; ix367626_correlation_regime; sp16_ibs_reversion_189023 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SHY", "BIL", "IEF", "QLD", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT", "SPY"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'IEF', 'QLD', 'GLD'], 'params': {'gauge': 'both', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 158, 'signal': 'ret', 'thr': 0.0, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': ['atr_size'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.99}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
