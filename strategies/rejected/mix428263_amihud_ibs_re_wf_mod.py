"""Backlog idea #428263 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix369420_amihud_regime; sp19_ibs_reversion_221085; ix367738_wf_model.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428263
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix369420_amihud_regime; sp19_ibs_reversion_221085; ix367738_wf_model."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "XLK", "TLT", "TQQQ"]
    trade_symbols = ["XLK", "TLT", "TQQQ", "SMH"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'XLK', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'XLK', 'risk_off': 'TLT', 'n': 42, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 3}, 'overlays': ['atr_size'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'gbm', 'train': 1500, 'thr': 0.275, 'min_train': 400}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
