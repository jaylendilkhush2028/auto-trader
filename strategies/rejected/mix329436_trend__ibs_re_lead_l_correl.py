"""Backlog idea #329436 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp18_trend_and_vol_215204; sp16_ibs_reversion_188374; g_lead_lqd_63_qld_ief; sp17_correlation_regime_202509.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 329436
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp18_trend_and_vol_215204; sp16_ibs_reversion_188374; g_lead_lqd_63_qld_ief; sp17_correlation_regime_202509."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "GLD", "TQQQ", "LQD", "QLD", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT"]
    trade_symbols = ["SPY", "QQQ", "GLD", "TQQQ", "QLD", "IEF"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 140, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'GLD', 'TLT', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 70, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
