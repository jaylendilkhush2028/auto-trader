"""Backlog idea #513161 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ratio_xhb_spy_200_sso_shy; g_breadth_countries_200_50_qld_ief; g_bscaled_multi_200_upro_shy; g_lead_lqd_63_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 513161
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ratio_xhb_spy_200_sso_shy; g_breadth_countries_200_50_qld_ief; g_bscaled_multi_200_upro_shy; g_lead_lqd_63_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "SSO", "SHY", "EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "QLD", "IEF", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "UPRO", "LQD"]
    trade_symbols = ["SSO", "SHY", "QLD", "IEF", "UPRO"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'QLD', 'IEF'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'UPRO', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'UPRO', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'SSO', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
