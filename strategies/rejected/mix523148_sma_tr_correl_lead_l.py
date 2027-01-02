"""Backlog idea #523148 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_sma_tqqq_250_d; evo505977_evo493729_auto486348_correlation_regime; g_lead_lqd_20_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523148
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_sma_tqqq_250_d; evo505977_evo493729_auto486348_correlation_regime; g_lead_lqd_20_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "GLD", "SPY", "LQD", "QLD", "SHY"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "SHY"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 250, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 14, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
