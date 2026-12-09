"""Backlog idea #55323 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_23824; sp2_correlation_regime_35619; g_sma_tqqq_150_w; sp1_ibs_reversion_19655.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55323
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_23824; sp2_correlation_regime_35619; g_sma_tqqq_150_w; sp1_ibs_reversion_19655."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "IEF", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "UPRO", "SSO", "TQQQ"]
    trade_symbols = ["QLD", "SHY", "SSO", "TQQQ", "UPRO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'IEF', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'UPRO', 'SSO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'cash', 'n': 15, 'lookback': 504, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO']}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
