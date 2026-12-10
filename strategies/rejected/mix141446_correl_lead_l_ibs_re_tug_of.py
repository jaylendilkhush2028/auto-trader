"""Backlog idea #141446 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto57769_correlation_regime; sp7_lead_lag_71725; sp1_ibs_reversion_19284; sp11_tug_of_war_regime_133527.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 141446
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto57769_correlation_regime; sp7_lead_lag_71725; sp1_ibs_reversion_19284; sp11_tug_of_war_regime_133527."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD", "LQD", "QQQ", "SHY", "IEF", "SSO", "SMH", "SPY"]
    trade_symbols = ["TQQQ", "GLD", "SMH", "XLK"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 158, 'q': 0.7, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IEF', 'GLD', 'SSO', 'SMH'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['SMH'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'tug_of_war_regime', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'XLK', 'risk_off': 'GLD', 'n': 10, 'mode': 'smi', 'ma': 50, 'thr': 0.01, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}], 'risk_parity': False}
    overlays = []
