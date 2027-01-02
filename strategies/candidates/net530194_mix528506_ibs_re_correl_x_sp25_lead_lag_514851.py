"""Backlog idea #530194 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix528506_ibs_re_correl and sp25_lead_lag_514851 | network link: their monthly returns correlate +0.06, estimated blend Sharpe 2.06.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 530194
    family = "blend"
    description = "Equal-risk blend of mix528506_ibs_re_correl and sp25_lead_lag_514851 | network link: their monthly returns correlate +0.06, estimated blend Sharpe 2.06."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["TQQQ", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "UPRO", "SHY", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.084, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['XLU', 'UPRO', 'SHY', 'IEF', 'XLK', 'SPY', 'SMH'], 'params': {'leader': 'XLU', 'n': 32, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': ['vol_target'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': True}
    overlays = []
