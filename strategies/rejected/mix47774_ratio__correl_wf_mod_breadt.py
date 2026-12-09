"""Backlog idea #47774 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ratio_kre_spy_200_sso_ief; sp1_correlation_regime_29801; sp1_wf_model_26914; g_breadth_countries_200_60_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 47774
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ratio_kre_spy_200_sso_ief; sp1_correlation_regime_29801; sp1_wf_model_26914; g_breadth_countries_200_60_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["KRE", "SPY", "SSO", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SHY", "SMH", "EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "QLD"]
    trade_symbols = ["SSO", "IEF", "TQQQ", "SHY", "SMH", "QLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['KRE', 'SPY', 'SSO', 'IEF'], 'params': {'num': 'KRE', 'den': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'ensemble', 'refit': 252, 'thr': 0.44}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'QLD', 'SHY'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200, 'threshold': 0.6, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
