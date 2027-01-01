"""Backlog idea #430107 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix373038_lead_lag; g_ratio_xly_xlp_200_upro_ief; ix374626_dollar_cycle_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430107
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix373038_lead_lag; g_ratio_xly_xlp_200_upro_ief; ix374626_dollar_cycle_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "TLT", "TQQQ", "GLD", "DIA", "UPRO", "IEF", "XLY", "XLP", "UUP"]
    trade_symbols = ["UPRO", "IEF", "QQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'GLD', 'DIA', 'UPRO', 'IEF'], 'params': {'leader': 'LQD', 'n': 454, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'UPRO', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'QQQ', 'GLD'], 'params': {'dollar': 'UUP', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 315, 'signal': 'pct', 'thr': 0.0, 'ma': 100, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
