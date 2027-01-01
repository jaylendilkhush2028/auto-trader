"""Backlog idea #438263 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix374736_ibs_reversion; ix376392_amihud_regime; ix376475_correlation_regime; g_lead_lqd_20_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438263
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix374736_ibs_reversion; ix376392_amihud_regime; ix376475_correlation_regime; g_lead_lqd_20_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "SPY", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "LQD", "IEF"]
    trade_symbols = ["TQQQ", "UPRO", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.294, 'exit': 0.4, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 50, 'freq': 'D', 'fast': 6}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 12, 'lookback': 315, 'q': 0.875, 'trend': 200, 'freq': 'W'}, 'overlays': ['breakeven'], 'trade_symbols': ['QLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
