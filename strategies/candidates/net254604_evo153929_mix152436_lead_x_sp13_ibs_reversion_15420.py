"""Backlog idea #254604 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo153929_mix152436_lead_l_volume_correl and sp13_ibs_reversion_154208 | network link: their monthly returns correlate +0.12, estimated blend Sharpe 1.80.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 254604
    family = "blend"
    description = "Equal-risk blend of evo153929_mix152436_lead_l_volume_correl and sp13_ibs_reversion_154208 | network link: their monthly returns correlate +0.12, estimated blend Sharpe 1.80."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "XLK", "IEF", "SPY", "XLY", "TQQQ", "QQQ", "TLT", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "GLD", "UPRO", "DIA"]
    trade_symbols = ["TQQQ", "IEF", "SPY", "TLT", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'XLY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'SPY', 'TLT'], 'params': {'gauge': 'QQQ', 'risk_on': 'SPY', 'risk_off': 'TLT', 'k': 1, 'vol_n': 50, 'hi': 1.75, 'lo': 0.7, 'move': 0.03, 'mode': 'filter', 'hold': 1, 'trend': 100, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TLT', 'TQQQ', 'UPRO', 'DIA'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 176, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'SPY'], 'params': {'entry': 0.16, 'exit': 0.4, 'max_hold': 6, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK']}], 'risk_parity': True}
    overlays = []
