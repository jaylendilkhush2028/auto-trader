"""Backlog idea #254606 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo153935_mix152508_lead_l_correl_volume and sp13_ibs_reversion_154208 | network link: their monthly returns correlate +0.10, estimated blend Sharpe 1.79.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 254606
    family = "blend"
    description = "Equal-risk blend of evo153935_mix152508_lead_l_correl_volume and sp13_ibs_reversion_154208 | network link: their monthly returns correlate +0.10, estimated blend Sharpe 1.79."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "TLT", "QQQ", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "TLT", "SPY", "GLD", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SHY', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 9, 'lookback': 189, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'SPY', 'TLT', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'SPY', 'risk_off': 'GLD', 'k': 1, 'vol_n': 50, 'hi': 1.75, 'lo': 0.7, 'move': 0.02, 'mode': 'filter', 'hold': 1, 'trend': 80, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'SPY'], 'params': {'entry': 0.16, 'exit': 0.4, 'max_hold': 6, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK']}], 'risk_parity': True}
    overlays = []
