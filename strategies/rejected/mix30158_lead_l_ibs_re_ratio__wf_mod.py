"""Backlog idea #30158 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_24408; sp1_ibs_reversion_19019; sp1_ratio_regime_23026; sp1_wf_model_25310.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30158
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_24408; sp1_ibs_reversion_19019; sp1_ratio_regime_23026; sp1_wf_model_25310."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "TLT", "SPY", "SHY", "SSO", "XLK", "SMH", "GLD", "IWM"]
    trade_symbols = ["SSO", "SHY", "XLK", "IWM", "GLD", "QQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY', 'SHY', 'SSO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.3, 'exit': 0.35, 'max_hold': 14, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'GLD', 'IWM'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 125, 'risk_on': ['IWM'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['IWM', 'GLD']}, {'family': 'wf_model', 'symbols': ['QQQ'], 'params': {'model': 'mlp', 'min_train': 400, 'train': 1250}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
