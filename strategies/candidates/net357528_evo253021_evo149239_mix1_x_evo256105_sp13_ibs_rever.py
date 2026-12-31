"""Backlog idea #357528 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo253021_evo149239_mix143089_lead_l_ratio__correl and evo256105_sp13_ibs_reversion_154498 | network link: their monthly returns correlate +0.07, estimated blend Sharpe 2.01.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 357528
    family = "blend"
    description = "Equal-risk blend of evo253021_evo149239_mix143089_lead_l_ratio__correl and evo256105_sp13_ibs_reversion_154498 | network link: their monthly returns correlate +0.07, estimated blend Sharpe 2.01."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "SMH", "QLD", "XLI", "XLU", "IEF", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "TQQQ"]
    trade_symbols = ["QLD", "SHY", "SPY", "TLT", "TQQQ", "IEF", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'SMH', 'QLD'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 124, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 10, 'lookback': 126, 'q': 0.7, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'SPY'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 6, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK']}], 'risk_parity': True}
    overlays = []
