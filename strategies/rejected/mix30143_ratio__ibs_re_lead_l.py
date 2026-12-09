"""Backlog idea #30143 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ratio_regime_22851; c5_ov_time_exit_g_ibs_smh_0p1_0p7_5_0; sp1_lead_lag_21693.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30143
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ratio_regime_22851; c5_ov_time_exit_g_ibs_smh_0p1_0p7_5_0; sp1_lead_lag_21693."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "GLD", "HYG", "QQQ", "IEF", "UPRO"]
    trade_symbols = ["SPY", "GLD", "SMH", "UPRO", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'GLD'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 125, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'UPRO'], 'params': {'leader': 'HYG', 'n': 135, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
