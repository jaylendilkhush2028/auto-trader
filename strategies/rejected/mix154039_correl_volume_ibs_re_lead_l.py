"""Backlog idea #154039 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp2_correlation_regime_35098; sp7_volume_reversal_73646; sp1_ibs_reversion_19284; auto53483_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 154039
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp2_correlation_regime_35098; sp7_volume_reversal_73646; sp1_ibs_reversion_19284; auto53483_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "GLD", "TQQQ", "IEF", "HYG", "SPY", "TLT"]
    trade_symbols = ["TQQQ", "GLD", "QQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 38, 'lookback': 126, 'q': 0.99, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'IEF', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'QQQ', 'risk_off': 'IEF', 'k': 1, 'vol_n': 100, 'hi': 2.0, 'lo': 0.7, 'move': 0.01, 'mode': 'filter', 'hold': 2, 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
