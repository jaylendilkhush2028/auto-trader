"""Backlog idea #431907 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix376435_correlation_regime; g_sma_qld_250_w; ix374626_dollar_cycle_regime; g_lead_hyg_20_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431907
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix376435_correlation_regime; g_sma_qld_250_w; ix374626_dollar_cycle_regime; g_lead_hyg_20_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "QLD", "UUP", "GLD", "HYG", "IEF"]
    trade_symbols = ["QLD", "QQQ", "GLD", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 15, 'lookback': 403, 'q': 0.7, 'trend': 150, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD']}, {'family': 'sma_trend', 'symbols': ['QLD'], 'params': {'n': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'QQQ', 'GLD'], 'params': {'dollar': 'UUP', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 315, 'signal': 'pct', 'thr': 0.0, 'ma': 100, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
