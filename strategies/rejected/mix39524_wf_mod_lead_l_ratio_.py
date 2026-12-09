"""Backlog idea #39524 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix31498_wf_model; sp1_lead_lag_23362; sp1_ratio_regime_23638.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39524
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix31498_wf_model; sp1_lead_lag_23362; sp1_ratio_regime_23638."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "LQD", "QQQ", "TLT", "SHY", "XLI", "XLU", "XLK", "SPY", "QLD"]
    trade_symbols = ["SMH", "SHY", "QLD"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'poly_logistic', 'refit': 101, 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'SMH'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['SMH'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'SHY', 'SPY', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
