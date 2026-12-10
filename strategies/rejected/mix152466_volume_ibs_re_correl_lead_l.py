"""Backlog idea #152466 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp7_volume_reversal_73499; sp1_ibs_reversion_21058; auto53678_correlation_regime; sp7_lead_lag_71984.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152466
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp7_volume_reversal_73499; sp1_ibs_reversion_21058; auto53678_correlation_regime; sp7_lead_lag_71984."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SPY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "GLD", "HYG", "IEF"]
    trade_symbols = ["QQQ", "TQQQ", "SHY", "IEF"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['QQQ', 'SPY'], 'params': {'gauge': 'QQQ', 'risk_on': 'QQQ', 'risk_off': 'cash', 'k': 1, 'vol_n': 50, 'hi': 1.2, 'lo': 1.0, 'move': 0.02, 'mode': 'filter', 'hold': 2, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
