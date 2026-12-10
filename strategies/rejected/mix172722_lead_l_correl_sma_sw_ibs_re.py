"""Backlog idea #172722 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp7_lead_lag_71433; sp5_correlation_regime_49971; sp9_sma_switch_103453; sp1_ibs_reversion_18936.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 172722
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp7_lead_lag_71433; sp5_correlation_regime_49971; sp9_sma_switch_103453; sp1_ibs_reversion_18936."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "SPY", "IEF", "QLD", "XLK", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "QQQ", "TLT", "GLD", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "SMH", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF', 'QLD', 'XLK', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 101, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SPY', 'IEF', 'GLD', 'TQQQ', 'SMH'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['SMH'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
