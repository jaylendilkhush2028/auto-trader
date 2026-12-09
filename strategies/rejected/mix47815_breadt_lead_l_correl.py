"""Backlog idea #47815 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_bscaled_style_200_sso_shy; sp1_lead_lag_22294; sp1_correlation_regime_28640.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47815
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_bscaled_style_200_sso_shy; sp1_lead_lag_22294; sp1_correlation_regime_28640."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "SSO", "SHY", "LQD", "QQQ", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT"]
    trade_symbols = ["SSO", "SHY", "QQQ", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'SSO', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'target': 'SSO', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'LQD', 'n': 316, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 504, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
