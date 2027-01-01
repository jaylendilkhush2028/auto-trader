"""Backlog idea #428325 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: evo232993_sp10_ibs_reversion_115959; sp12_amihud_regime_146796; g_band_tqqq_200_0p01; g_breadth_countries_200_60_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428325
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: evo232993_sp10_ibs_reversion_115959; sp12_amihud_regime_146796; g_band_tqqq_200_0p01; g_breadth_countries_200_60_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "UPRO", "TLT", "QQQ", "EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "SHY"]
    trade_symbols = ["TQQQ", "TLT", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.216, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 250, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.01}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'TQQQ', 'SHY'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200, 'threshold': 0.6, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
