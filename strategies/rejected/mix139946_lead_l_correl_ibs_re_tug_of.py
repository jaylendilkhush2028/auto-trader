"""Backlog idea #139946 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_24053; sp2_correlation_regime_34634; sp7_ibs_reversion_71036; sp11_tug_of_war_regime_133204.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 139946
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_24053; sp2_correlation_regime_34634; sp7_ibs_reversion_71036; sp11_tug_of_war_regime_133204."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "DIA", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IWM", "UPRO", "QLD"]
    trade_symbols = ["TQQQ", "SHY", "UPRO", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'DIA', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'IWM', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.18, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'tug_of_war_regime', 'symbols': ['DIA', 'QLD'], 'params': {'gauge': 'DIA', 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 5, 'mode': 'intraday', 'ma': 100, 'thr': 0.02, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD']}], 'risk_parity': False}
    overlays = []
