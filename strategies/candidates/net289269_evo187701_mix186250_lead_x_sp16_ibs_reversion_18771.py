"""Backlog idea #289269 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo187701_mix186250_lead_l_correl_inflat and sp16_ibs_reversion_187715 | network link: their monthly returns correlate +0.14, estimated blend Sharpe 1.80.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 289269
    family = "blend"
    description = "Equal-risk blend of evo187701_mix186250_lead_l_correl_inflat and sp16_ibs_reversion_187715 | network link: their monthly returns correlate +0.14, estimated blend Sharpe 1.80."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "SPY", "IEF", "QLD", "XLK", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "TIP"]
    trade_symbols = ["TQQQ", "IEF", "SPY", "XLB", "QQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF', 'QLD', 'XLK', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'TQQQ', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 504, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'inflation_surge_regime', 'symbols': ['TIP', 'IEF', 'SPY', 'XLB'], 'params': {'gauge': 'breakeven', 'growth': 'SPY', 'hedge': 'XLB', 'n': 189, 'signal': 'ret', 'thr': 0.04, 'lookback': 504, 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['SPY', 'XLB']}, {'family': 'ibs_reversion', 'symbols': ['QQQ', 'SPY'], 'params': {'entry': 0.15, 'exit': 0.64, 'max_hold': 12, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ']}], 'risk_parity': True}
    overlays = []
