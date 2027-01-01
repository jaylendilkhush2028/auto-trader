"""Backlog idea #436372 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix371121_lead_lag; ix378220_ibs_reversion; sp23_correlation_regime_431993 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436372
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix371121_lead_lag; ix378220_ibs_reversion; sp23_correlation_regime_431993 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "TQQQ", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "GLD"]
    trade_symbols = ["TQQQ", "SHY", "SMH", "SPY", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['atr_filter'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.135, 'exit': 0.7, 'max_hold': 20, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'GLD', 'n': 8, 'lookback': 199, 'q': 0.792, 'trend': 188, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
