"""Backlog idea #95416 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto57683_lead_lag; ix54685_correlation_regime; sp1_ibs_reversion_19404; sp7_semivariance_regime_74581.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95416
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto57683_lead_lag; ix54685_correlation_regime; sp1_ibs_reversion_19404; sp7_semivariance_regime_74581."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "TLT", "SPY", "SHY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "GLD", "SSO"]
    trade_symbols = ["TQQQ", "TLT", "UPRO", "GLD", "SSO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 45, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['QQQ', 'SSO'], 'params': {'gauge': 'QQQ', 'risk_on': 'SSO', 'risk_off': 'cash', 'n': 15, 'lookback': 126, 'q': 0.85, 'mode': 'scale', 'target': 0.2, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO']}], 'risk_parity': False}
    overlays = []
