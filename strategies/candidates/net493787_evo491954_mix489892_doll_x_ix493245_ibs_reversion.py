"""Backlog idea #493787 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo491954_mix489892_dollar_ratio__correl and ix493245_ibs_reversion | network link: their monthly returns correlate +0.14, estimated blend Sharpe 2.02.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 493787
    family = "blend"
    description = "Equal-risk blend of evo491954_mix489892_dollar_ratio__correl and ix493245_ibs_reversion | network link: their monthly returns correlate +0.14, estimated blend Sharpe 2.02."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["UUP", "SMH", "IEF", "SPY", "XHB", "SSO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "TQQQ"]
    trade_symbols = ["SMH", "IEF", "SSO", "TQQQ", "XLK"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 303, 'signal': 'pct', 'thr': 0.15, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'SPY'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 6, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK']}], 'risk_parity': True}
    overlays = []
