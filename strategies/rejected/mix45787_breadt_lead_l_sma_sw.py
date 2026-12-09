"""Backlog idea #45787 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_bscaled_countries_200_qld_ief; sp1_lead_lag_24091; sp3_sma_switch_42425.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45787
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_bscaled_countries_200_qld_ief; sp1_lead_lag_24091; sp3_sma_switch_42425."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "QLD", "IEF", "LQD", "QQQ", "GLD", "SPY"]
    trade_symbols = ["QLD", "IEF", "QQQ", "GLD"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'QLD', 'IEF'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200, 'target': 'QLD', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'QLD'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'n': 300, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
