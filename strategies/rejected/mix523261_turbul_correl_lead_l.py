"""Backlog idea #523261 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp24_turbulence_regime_498253; evo505976_evo493729_auto486348_correlation_regime; g_lead_lqd_63_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523261
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp24_turbulence_regime_498253; evo505976_evo493729_auto486348_correlation_regime; g_lead_lqd_63_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "EFA", "EEM", "UPRO", "XLP", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "GLD", "LQD", "QLD"]
    trade_symbols = ["UPRO", "XLP", "TQQQ", "GLD", "QLD", "IEF"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'UPRO', 'XLP'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 126, 'smooth': 10, 'rank_n': 252, 'off_q': 0.8, 'on_q': 0.5, 'risk_on': 'UPRO', 'risk_off': 'XLP', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['UPRO', 'XLP']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
