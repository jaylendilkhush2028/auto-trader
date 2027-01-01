"""Backlog idea #434843 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp23_stock_bond_corr_regime_431681; ix371171_wf_model; g_breadth_industries_200_50_qld_ief; g_lead_hyg_20_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434843
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp23_stock_bond_corr_regime_431681; ix371171_wf_model; g_breadth_industries_200_50_qld_ief; g_lead_hyg_20_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "SPY", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QLD", "IEF", "HYG", "TQQQ"]
    trade_symbols = ["SMH", "TLT", "XLK", "QLD", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY', 'SMH'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 21, 'trend': 240}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'wf_model', 'symbols': ['XLK'], 'params': {'model': 'elastic_net', 'refit': 101, 'thr': 0.44}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
