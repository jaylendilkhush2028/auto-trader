"""Backlog idea #439956 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp23_carry_unwind_regime_432718; ix376475_correlation_regime; g_lead_hyg_20_upro_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 439956
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp23_carry_unwind_regime_432718; ix376475_correlation_regime; g_lead_hyg_20_upro_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["FXY", "QLD", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "HYG", "UPRO", "SHY"]
    trade_symbols = ["QLD", "GLD", "UPRO", "SHY"]
    params = {'parts': [{'family': 'carry_unwind_regime', 'symbols': ['FXY', 'QLD', 'GLD'], 'params': {'funding': 'FXY', 'target': 'none', 'n': 15, 'vol_n': 126, 'enter': 2.0, 'exit': 0.25, 'risk_on': 'QLD', 'risk_off': 'GLD', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 12, 'lookback': 315, 'q': 0.875, 'trend': 200, 'freq': 'W'}, 'overlays': ['breakeven'], 'trade_symbols': ['QLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': False}
    overlays = []
