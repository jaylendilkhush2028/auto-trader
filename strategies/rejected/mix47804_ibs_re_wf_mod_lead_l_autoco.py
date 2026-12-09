"""Backlog idea #47804 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20910; sp1_wf_model_27252; sp1_lead_lag_22667; sp3_autocorr_switch_43064.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47804
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20910; sp1_wf_model_27252; sp1_lead_lag_22667; sp3_autocorr_switch_43064."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SMH", "HYG", "QQQ", "SHY", "SPY", "IWM", "GLD", "QLD"]
    trade_symbols = ["TQQQ", "SMH", "QLD", "GLD", "SPY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.64}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'logistic', 'thr': 0.44}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IWM', 'GLD', 'QLD'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'autocorr_switch', 'symbols': ['SPY', 'GLD'], 'params': {'anchor': 'SPY', 'risk_on': 'SPY', 'risk_off': 'GLD', 'stat': 'ac1', 'n': 63, 'band': 0.05, 'trend_n': 20, 'rev_n': 1, 'neutral': 'trend', 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': False}
    overlays = []
