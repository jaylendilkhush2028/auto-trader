"""Backlog idea #78405 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp5_amihud_regime_51037; g_bscaled_countries_200_tqqq_shy; sp1_lead_lag_23130.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78405
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp5_amihud_regime_51037; g_bscaled_countries_200_tqqq_shy; sp1_lead_lag_23130."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "TLT", "EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "SHY", "HYG", "SPY"]
    trade_symbols = ["TQQQ", "TLT", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['QQQ', 'TQQQ', 'TLT'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 5, 'lookback': 756, 'q': 0.95, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 2}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'breadth_scaled', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'TQQQ', 'SHY'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
