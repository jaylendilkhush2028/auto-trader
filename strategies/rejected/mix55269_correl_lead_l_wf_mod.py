"""Backlog idea #55269 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix38970_correlation_regime; sp1_lead_lag_22200; sp1_wf_model_27057.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55269
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix38970_correlation_regime; sp1_lead_lag_22200; sp1_wf_model_27057."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "LQD", "QQQ", "SHY", "IEF", "QLD"]
    trade_symbols = ["UPRO", "IEF", "QLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 10, 'lookback': 756, 'q': 0.8, 'trend': 150, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'UPRO', 'IEF'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'wf_model', 'symbols': ['QLD'], 'params': {'model': 'ensemble', 'thr': 0.275, 'train': 800}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
