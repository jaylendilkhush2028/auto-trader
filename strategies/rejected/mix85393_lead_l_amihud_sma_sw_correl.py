"""Backlog idea #85393 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_hyg_63_qld_ief; sp6_amihud_regime_67261; g_lrs_qqq_150_tqqq_gld; auto57641_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85393
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_hyg_63_qld_ief; sp6_amihud_regime_67261; g_lrs_qqq_150_tqqq_gld; auto57641_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QLD", "IEF", "IWM", "SMH", "SHY", "XLK", "TQQQ", "QQQ", "GLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "SHY", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'SHY', 'XLK', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 5, 'lookback': 252, 'q': 0.75, 'mode': 'avoid', 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.9, 'trend': 300, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
