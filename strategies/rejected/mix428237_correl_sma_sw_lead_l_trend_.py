"""Backlog idea #428237 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix369366_correlation_regime; ix369484_sma_switch; g_lead_lqd_63_sso_shy; ix367566_trend_and_vol.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428237
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix369366_correlation_regime; ix369484_sma_switch; g_lead_lqd_63_sso_shy; ix367566_trend_and_vol."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "IEF", "QQQ", "SSO", "SHY", "LQD", "SPY", "GLD"]
    trade_symbols = ["QLD", "IEF", "SHY", "SSO", "SPY", "XLK", "GLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'IEF', 'n': 30, 'lookback': 126, 'q': 0.7, 'trend': 0, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'SSO', 'SHY', 'QLD'], 'params': {'on': 'QQQ', 'n': 240, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'SSO', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 400, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'atr_filter'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
