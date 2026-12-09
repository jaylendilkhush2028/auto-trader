"""Backlog idea #30106 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_rs_spy_qqq_63; sp1_ibs_reversion_19217; sp1_lead_lag_22127.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30106
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_rs_spy_qqq_63; sp1_ibs_reversion_19217; sp1_lead_lag_22127."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "XLK", "HYG", "SHY", "DIA", "UPRO", "SMH"]
    trade_symbols = ["SPY", "QQQ", "XLK", "SMH", "SHY"]
    params = {'parts': [{'family': 'relative_strength_switch', 'symbols': ['SPY', 'QQQ'], 'params': {'a': 'SPY', 'b': 'QQQ', 'n': 63, 'freq': 'W', 'abs_filter': False}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'DIA', 'UPRO', 'SMH'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': False}
    overlays = []
