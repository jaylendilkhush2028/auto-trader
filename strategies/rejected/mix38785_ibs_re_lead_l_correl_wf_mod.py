"""Backlog idea #38785 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20707; sp1_lead_lag_23260; sp1_correlation_regime_27858; sp1_wf_model_26348.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38785
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20707; sp1_lead_lag_23260; sp1_correlation_regime_27858; sp1_wf_model_26348."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "LQD", "XLK", "IEF", "QQQ", "SPY", "UPRO", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["SMH", "UPRO", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.18, 'exit': 0.875, 'max_hold': 2, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SPY', 'UPRO'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 42, 'lookback': 126, 'q': 0.6, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'poly_logistic', 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
