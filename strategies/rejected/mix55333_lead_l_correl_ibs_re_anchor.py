"""Backlog idea #55333 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_21632; sp1_correlation_regime_28843; sp1_ibs_reversion_19172; sp2_anchor_52w_37827.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55333
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_21632; sp1_correlation_regime_28843; sp1_ibs_reversion_19172; sp2_anchor_52w_37827."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "XLK", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 64, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'anchor_52w', 'symbols': ['DIA', 'SMH'], 'params': {'anchor': 'DIA', 'risk_on': 'SMH', 'risk_off': 'cash', 'window': 126, 'hist': 756, 'beta': 1.0, 'mode': 'level', 'freq': 'W', 'thr': 0.98}, 'overlays': [], 'trade_symbols': ['SMH']}], 'risk_parity': False}
    overlays = []
