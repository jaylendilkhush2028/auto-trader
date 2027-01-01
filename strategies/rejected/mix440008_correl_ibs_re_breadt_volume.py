"""Backlog idea #440008 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp23_correlation_regime_432032; ix381703_ibs_reversion; g_breadth_industries_200_50_qld_shy; ix381782_volume_reversal.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 440008
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp23_correlation_regime_432032; ix381703_ibs_reversion; g_breadth_industries_200_50_qld_shy; ix381782_volume_reversal."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SPY", "SSO", "TQQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SHY", "QQQ", "IEF"]
    trade_symbols = ["TQQQ", "SMH", "QLD", "SHY", "QQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'SPY', 'SSO', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 188, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.14, 'exit': 0.48, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'IEF'], 'params': {'gauge': 'QQQ', 'risk_on': 'QQQ', 'risk_off': 'IEF', 'k': 1, 'vol_n': 200, 'hi': 2.0, 'lo': 0.99, 'move': 0.01, 'mode': 'filter', 'hold': 2, 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
