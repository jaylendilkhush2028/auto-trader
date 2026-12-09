"""Backlog idea #39552 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_22904; g_breadth_industries_200_50_qld_shy; sp1_correlation_regime_28543; sp1_wf_model_25069.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39552
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_22904; g_breadth_industries_200_50_qld_shy; sp1_correlation_regime_28543; sp1_wf_model_25069."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO"]
    trade_symbols = ["SMH", "SHY", "QLD", "UPRO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SMH'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['SMH'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 30, 'lookback': 126, 'q': 0.85, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'poly_logistic', 'thr': 0.275, 'min_train': 400}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
