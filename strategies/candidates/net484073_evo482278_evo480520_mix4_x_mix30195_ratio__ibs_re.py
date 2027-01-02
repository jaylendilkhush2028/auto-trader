"""Backlog idea #484073 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo482278_evo480520_mix478792_sma_sw_lead_l and mix30195_ratio__ibs_re | network link: their monthly returns correlate +0.30, estimated blend Sharpe 1.90.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 484073
    family = "blend"
    description = "Equal-risk blend of evo482278_evo480520_mix478792_sma_sw_lead_l and mix30195_ratio__ibs_re | network link: their monthly returns correlate +0.30, estimated blend Sharpe 1.90."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "QQQ", "GLD", "TQQQ", "SMH", "HYG", "XLK", "TLT", "IEF", "XLI", "XLU", "UPRO"]
    trade_symbols = ["SMH", "GLD", "TQQQ", "IEF", "QQQ", "UPRO"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['SPY', 'QQQ', 'GLD', 'TQQQ', 'SMH'], 'params': {'on': 'SPY', 'n': 96, 'risk_on': ['SMH'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 75, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'scale_out'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['UPRO', 'SPY'], 'params': {'entry': 0.158, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO']}], 'risk_parity': True}
    overlays = []
